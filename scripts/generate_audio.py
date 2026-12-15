#!/usr/bin/env python3
"""ElevenLabs audiobook generation for library books.

Reads TTS sidecars + lexicon + voice config, calls the ElevenLabs API per
paragraph, concatenates per-chapter MP3s with timing sidecars, writes the
result into assets.wheelofheaven.world/audio/.

Idempotent: re-runs skip already-generated paragraphs. Re-runs after
lexicon/voice/text edits re-generate only the affected paragraphs.

Setup:
    pip install pyyaml requests
    brew install ffmpeg       # for concat + duration
    export ELEVENLABS_API_KEY="sk_..."

Usage:
    python3 data-library/scripts/generate_audio.py --slug the-book-which-tells-the-truth --chapter 1 --lang en
    python3 data-library/scripts/generate_audio.py --slug the-book-which-tells-the-truth --lang en  # whole book
    python3 data-library/scripts/generate_audio.py --slug ... --lang en --dry-run   # report cost, no API calls

Cost estimate:
    Each ElevenLabs API call charges per character. The script reports a
    running total of characters sent and the estimated cost based on the
    pricing tier passed via --price-per-1k (default $0.30 for creator tier).
"""

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import wave
from pathlib import Path

try:
    import yaml
except ImportError:
    print('Install PyYAML: pip install pyyaml', file=sys.stderr)
    sys.exit(1)
try:
    import requests
except ImportError:
    print('Install requests: pip install requests', file=sys.stderr)
    sys.exit(1)

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lexicon import apply_ssml, apply_fallback, relabel_to_display  # noqa: E402

LIB = Path(__file__).resolve().parent.parent  # data-library/
ASSETS_AUDIO = LIB.parent / 'assets.wheelofheaven.world' / 'audio'
WORK = LIB / 'audio' / '_work'

ELEVENLABS_API = 'https://api.elevenlabs.io/v1'

# Clips a dry run has already counted as new: both versions of a chapter
# share their unchanged clips, and a dry run must not count one twice.
DRY_RUN_COUNTED: set = set()


# ===== Config loading =====

def load_voices_config() -> dict:
    return yaml.safe_load((LIB / 'audio' / 'voices.yaml').read_text())


def load_treatments_config() -> dict:
    """Per-speaker ffmpeg filter chains (v3). Optional file — returns {} if
    treatments.yaml is missing, which means every paragraph passes through
    untreated (v1/v2 behavior). Schema: {treatments: {Speaker: {filter: str}}}."""
    path = LIB / 'audio' / 'treatments.yaml'
    if not path.exists():
        return {}
    data = yaml.safe_load(path.read_text()) or {}
    return (data.get('treatments') or {})


def treatment_filter(treatments_cfg: dict, speaker: str) -> str:
    """Return the ffmpeg filter chain for a speaker, or '' for no treatment."""
    spk = treatments_cfg.get(speaker) or {}
    return spk.get('filter', '') or ''


def load_normalize_filter() -> str:
    """Global loudness-normalization filter appended to every paragraph.
    Read from treatments.yaml `normalize:`; '' if absent (no normalization)."""
    path = LIB / 'audio' / 'treatments.yaml'
    if not path.exists():
        return ''
    data = yaml.safe_load(path.read_text()) or {}
    return data.get('normalize', '') or ''


def resolve_voice(cfg: dict, speaker: str, lang: str) -> tuple[str, dict]:
    """Return (voice_id, settings_dict) for a (speaker, lang). Raises if unset."""
    lang_voices = (cfg.get('voices') or {}).get(lang) or {}
    spk_cfg = lang_voices.get(speaker) or {}
    voice_id = spk_cfg.get('voice_id')
    if not voice_id:
        raise ValueError(
            f'No voice_id set for ({speaker!r}, {lang!r}) in voices.yaml. '
            'Pick a voice from https://elevenlabs.io/app/voice-library and '
            'set voice_id in the (speaker, lang) entry.'
        )
    defaults = (cfg.get('defaults') or {}).get(speaker, {})
    settings = {
        'stability': spk_cfg.get('stability', defaults.get('stability', 0.5)),
        'similarity_boost': spk_cfg.get('similarity_boost', defaults.get('similarity_boost', 0.75)),
        'style': spk_cfg.get('style', defaults.get('style', 0.0)),
        'use_speaker_boost': spk_cfg.get('use_speaker_boost', defaults.get('use_speaker_boost', True)),
    }
    return voice_id, settings


# ===== TTS sidecar + source loading =====

def load_sidecar(slug: str, chap: int, lang: str) -> dict:
    path = LIB / slug / 'tts' / f'chapter-{chap}.{lang}.json'
    if not path.exists():
        return {}
    return json.loads(path.read_text())


def load_chapter(slug: str, chap: int) -> dict:
    return json.loads((LIB / slug / f'chapter-{chap}.json').read_text())


# ===== ElevenLabs API =====

import base64

def call_elevenlabs(
    text: str,
    voice_id: str,
    settings: dict,
    model: str,
    api_key: str,
    timeout: int = 120,
    max_retries: int = 4,
) -> tuple[bytes, dict]:
    """POST text to ElevenLabs `with-timestamps`, return (mp3_bytes, alignment).

    alignment is {characters: [str], character_start_times_seconds: [float],
    character_end_times_seconds: [float]} — one entry per output character
    in the text the model received (so SSML tag characters are present too,
    we strip those when grouping into words downstream).

    Handles rate-limit retry.
    """
    url = f'{ELEVENLABS_API}/text-to-speech/{voice_id}/with-timestamps'
    headers = {
        'xi-api-key': api_key,
        'Content-Type': 'application/json',
        'Accept': 'application/json',
    }
    body = {
        'text': text,
        'model_id': model,
        'voice_settings': settings,
    }
    backoff = 2.0
    for attempt in range(max_retries):
        resp = requests.post(url, headers=headers, json=body, timeout=timeout)
        if resp.status_code == 200:
            payload = resp.json()
            audio_bytes = base64.b64decode(payload['audio_base64'])
            alignment = payload.get('alignment') or {}
            return audio_bytes, alignment
        if resp.status_code == 429:
            # Rate limit — exponential backoff
            wait = backoff * (2 ** attempt)
            print(f'    rate-limited, sleeping {wait}s …')
            time.sleep(wait)
            continue
        # Other errors — show body and raise
        raise RuntimeError(f'ElevenLabs API {resp.status_code}: {resp.text[:500]}')
    raise RuntimeError('ElevenLabs API rate-limited beyond retries')


# ===== Caching =====

def cache_key(text: str, voice_id: str, settings: dict, model: str) -> str:
    """Hash inputs so cache invalidates when any of text/voice/settings/model change."""
    h = hashlib.sha256()
    h.update(text.encode('utf-8'))
    h.update(voice_id.encode('ascii'))
    h.update(model.encode('ascii'))
    h.update(json.dumps(settings, sort_keys=True).encode('utf-8'))
    return h.hexdigest()[:16]


def paragraph_audio_path(slug: str, lang: str, chap: int, pn: int, suffix: str = '') -> Path:
    return WORK / slug / lang / f'c{chap}' / f'p{pn}{suffix}.mp3'


def paragraph_meta_path(slug: str, lang: str, chap: int, pn: int, suffix: str = '') -> Path:
    return WORK / slug / lang / f'c{chap}' / f'p{pn}{suffix}.meta.json'


def paragraph_alignment_path(slug: str, lang: str, chap: int, pn: int, suffix: str = '') -> Path:
    """Raw char-level alignment from ElevenLabs, before word grouping."""
    return WORK / slug / lang / f'c{chap}' / f'p{pn}{suffix}.alignment.json'


def paragraph_treated_path(slug: str, lang: str, chap: int, pn: int, suffix: str = '') -> Path:
    """v3: per-speaker treatment output (ffmpeg-filtered cache copy)."""
    return WORK / slug / lang / f'c{chap}' / f'p{pn}{suffix}.treated.mp3'


def treatment_cache_key(filter_str: str) -> str:
    """Short hash so a filter change invalidates the treated cache."""
    if not filter_str:
        return 'raw'
    return hashlib.sha256(filter_str.encode('utf-8')).hexdigest()[:12]


def apply_treatment(raw_path: Path, treated_path: Path, filter_str: str) -> Path:
    """Run raw_path through `filter_str` and write to treated_path, preserving
    the original input duration to within ~10 ms (so word timings stay valid).

    The duration preservation uses `apad,atrim` after the user filter chain
    to handle reverb-style filters that extend the audio with a decay tail
    — pad to 1.5x the input duration first (covers any echo tail) then trim
    back to the exact input duration. EQ-only chains see no audible change
    from the apad/atrim wrap (it's a no-op when there's no tail).

    Returns the path it wrote to. If filter_str is empty, returns raw_path
    unchanged (no treatment).
    """
    if not filter_str:
        return raw_path
    raw_duration = ffprobe_duration(raw_path)
    pad_duration = raw_duration * 1.5
    # filter chain: user filter → apad (extend with silence beyond any tail)
    #               → atrim to original duration → asetpts (rebase PTS)
    full_chain = (
        f'{filter_str},'
        f'apad=whole_dur={pad_duration},'
        f'atrim=0:{raw_duration},'
        f'asetpts=PTS-STARTPTS'
    )
    treated_path.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        ['ffmpeg', '-y', '-loglevel', 'error',
         '-i', str(raw_path),
         '-af', full_chain,
         '-acodec', 'libmp3lame', '-b:a', '128k',
         str(treated_path)],
        capture_output=True, check=True,
    )
    return treated_path


def splits_a_word(before: str, after: str, entry: dict) -> bool:
    """Do two consecutive text pieces of a unit meet without a space in
    the unit's own text (the cut fell inside a word)?"""
    a, b = before.rstrip(), after.lstrip()
    if not a or not b or a != before or b != after:
        return False
    joined = a[-12:] + b[:12]
    sources = [entry.get('text', '')] + [pt.get('text', '') for pt in entry.get('parts') or []]
    return any(joined in src for src in sources)


def group_chars_to_words(alignment: dict, offset_seconds: float) -> list[dict]:
    """Collapse ElevenLabs char-level alignment into word-level timings.

    SSML tag characters (anything between `<` and `>`) are skipped so the
    word stream maps back to the displayed text. Whitespace characters
    delimit words; consecutive whitespace collapses. Each emitted word
    carries start/end times offset by `offset_seconds` so the chapter-
    level timing is monotonic across the concatenated MP3.

    Returns [{w, start, end}] where times are rounded to 3 decimals.
    """
    chars = alignment.get('characters') or []
    starts = alignment.get('character_start_times_seconds') or []
    ends = alignment.get('character_end_times_seconds') or []
    if not chars or len(chars) != len(starts) or len(chars) != len(ends):
        return []

    words: list[dict] = []
    cur_chars: list[str] = []
    cur_start = None
    cur_end = None
    in_tag = False
    for c, s, e in zip(chars, starts, ends):
        if c == '<':
            in_tag = True
            continue
        if c == '>':
            in_tag = False
            continue
        if in_tag:
            continue
        if c.isspace():
            if cur_chars:
                words.append({
                    'w': ''.join(cur_chars),
                    'start': round(cur_start + offset_seconds, 3),
                    'end': round(cur_end + offset_seconds, 3),
                })
                cur_chars = []
                cur_start = None
                cur_end = None
            continue
        cur_chars.append(c)
        if cur_start is None:
            cur_start = s
        cur_end = e
    if cur_chars:
        words.append({
            'w': ''.join(cur_chars),
            'start': round(cur_start + offset_seconds, 3),
            'end': round(cur_end + offset_seconds, 3),
        })
    return words


def bound_word_timings(paragraph: dict):
    """Keep provider alignment inside the playable clip, including its tail.

    Provider timestamps can extend slightly beyond the decoded audio. Do not
    let the last word's highlight spill into the next paragraph or its pause.
    """
    for word in paragraph.get('words', []):
        word['start'] = min(paragraph['end'], max(paragraph['start'], word['start']))
        word['end'] = min(paragraph['end'], max(word['start'], word['end']))


# ===== ffmpeg helpers =====

def ffprobe_duration(mp3_path: Path) -> float:
    """Return duration in seconds (float)."""
    result = subprocess.run(
        ['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
         '-of', 'default=noprint_wrappers=1:nokey=1', str(mp3_path)],
        capture_output=True, text=True, check=True,
    )
    return float(result.stdout.strip())


def ffmpeg_silence(out_path: Path, duration_seconds: float):
    """Generate a silent MP3 of given duration."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        ['ffmpeg', '-y', '-f', 'lavfi', '-i',
         f'anullsrc=r=22050:cl=mono',
         '-t', str(duration_seconds),
         '-acodec', 'libmp3lame', '-b:a', '128k',
         str(out_path)],
        capture_output=True, check=True,
    )


def prepare_concat_piece(source: Path, sample_rate: int = 44100,
                         channels: int = 1) -> tuple[Path, float]:
    """Decode once to a common lossless format and measure playable samples.

    Raw and treated MP3 durations can differ, including encoder padding.
    Summing raw clip durations while playing treated clips accumulates drift.
    Use the same decoded samples for both the timeline and concatenation.
    Cache by source bytes so refreshed narration invalidates the decoded clip.
    """
    suffix = '.concat.wav' if (sample_rate, channels) == (44100, 1) else f'.concat-{sample_rate}-{channels}.wav'
    decoded = source.with_suffix(suffix)
    metadata = decoded.with_suffix('.meta.json')
    key = hashlib.sha256(source.read_bytes()).hexdigest()
    if decoded.exists() and metadata.exists():
        cached = json.loads(metadata.read_text())
        if (cached.get('source_sha256') == key
                and cached.get('sample_rate') == sample_rate
                and cached.get('channels', 1) == channels):
            return decoded, cached['duration_seconds']
    # Separate chapter jobs can share silence or ambient cache entries.
    # Publish complete files atomically so another reader never sees a
    # partially decoded WAV or partially written metadata.
    with tempfile.NamedTemporaryFile(dir=source.parent, suffix='.wav', delete=False) as temp:
        temporary = Path(temp.name)
    try:
        subprocess.run([
            'ffmpeg', '-y', '-xerror', '-loglevel', 'error', '-i', str(source),
            '-map', '0:a:0', '-ar', str(sample_rate), '-ac', str(channels), '-c:a', 'pcm_s16le',
            str(temporary),
        ], capture_output=True, check=True)
        with wave.open(str(temporary), 'rb') as samples:
            duration = samples.getnframes() / samples.getframerate()
        temporary.replace(decoded)
        with tempfile.NamedTemporaryFile(mode='w', dir=source.parent, suffix='.json', delete=False) as temp:
            temporary = Path(temp.name)
            json.dump({
                'source_sha256': key, 'sample_rate': sample_rate, 'channels': channels,
                'duration_seconds': duration,
            }, temp, indent=2)
            temp.write('\n')
        temporary.replace(metadata)
    finally:
        temporary.unlink(missing_ok=True)
    return decoded, duration


def concat_pcm_files(parts: list[Path], out_path: Path, codec_args: list[str],
                     sample_rate: int = 44100, channels: int = 1):
    """Join PCM frames, then encode once, avoiding per-file decoder state.

    In particular, a FLAC concat demuxer can retain the first clip's stream
    metadata and silently drop later silence frames with different block sizes.
    Raw PCM concatenation preserves every speech and silence sample.
    """
    out_path.parent.mkdir(parents=True, exist_ok=True)
    joined = out_path.with_suffix('.joined.wav')
    try:
        with wave.open(str(joined), 'wb') as target:
            target.setparams((channels, 2, sample_rate, 0, 'NONE', 'not compressed'))
            for path in parts:
                with wave.open(str(path), 'rb') as source:
                    if (source.getnchannels(), source.getsampwidth(), source.getframerate()) != (channels, 2, sample_rate):
                        raise ValueError(f'Incompatible PCM format: {path}')
                    while chunk := source.readframes(65536):
                        target.writeframesraw(chunk)
        subprocess.run([
            'ffmpeg', '-y', '-xerror', '-loglevel', 'error', '-i', str(joined),
            *codec_args, str(out_path),
        ], capture_output=True, check=True)
    finally:
        joined.unlink(missing_ok=True)


def ffmpeg_concat(parts: list[Path], out_path: Path, reencode: bool = False):
    """Concatenate MP3 files into one.

    When `reencode` is False (default), uses concat demuxer with `-c copy`
    — fast, bit-exact stream copy. Works when all parts share encoder
    metadata (e.g. v1/v2 pipeline where every paragraph comes straight
    from ElevenLabs).

    When `reencode` is True, encode through libmp3lame on the way out.
    The chapter generator supplies uniform decoded PCM pieces and measures
    those same pieces for timing. Re-encoding alone is insufficient if the
    timing was measured from different (e.g. untreated) MP3 files.
    """
    if reencode and all(p.suffix == '.wav' for p in parts):
        concat_pcm_files(parts, out_path, ['-c:a', 'libmp3lame', '-b:a', '128k'])
        return
    out_path.parent.mkdir(parents=True, exist_ok=True)
    list_file = out_path.with_suffix('.concat.txt')
    list_file.write_text('\n'.join(f"file '{p.resolve()}'" for p in parts) + '\n')
    try:
        cmd = ['ffmpeg', '-y', '-loglevel', 'error',
               '-f', 'concat', '-safe', '0',
               '-i', str(list_file)]
        if reencode:
            cmd += ['-c:a', 'libmp3lame', '-b:a', '128k']
        else:
            cmd += ['-c', 'copy']
        cmd += [str(out_path)]
        subprocess.run(cmd, capture_output=True, check=True)
    finally:
        list_file.unlink(missing_ok=True)


# ===== Main per-chapter generation =====

def load_audioplay_manifest(slug: str) -> dict:
    """Load {slug}/audioplay/manifest.yaml (Phase 3+). {} if absent."""
    path = LIB / slug / 'audioplay' / 'manifest.yaml'
    if not path.exists():
        return {}
    return yaml.safe_load(path.read_text()) or {}


def generate_chapter(
    slug,
    chap,
    lang,
    voices_cfg,
    api_key,
    dry_run=False,
    price_per_1k=0.30,
    treatments_cfg=None,
    normalize_filter='',
    audioplay_cfg=None,
    variant='plain',
):
    """Generate audio for one chapter. Returns stats dict.

    `variant` is 'plain' (c{N}.mp3: the text as printed, citation marks
    not read) or 'cites' (c{N}.cites.mp3: the same reading with each
    citation read where the sidecar's `cited` list places it, in the
    AudioplayNarrator voice). The listener chooses between them in the
    player. Pieces whose text is the same in both versions share one
    cached clip; a chapter without citations has no 'cites' version.

    `treatments_cfg` is the per-speaker ffmpeg filter map from
    treatments.yaml (v3). When provided, each paragraph is post-processed
    through its speaker's filter chain before chapter concat, with the
    output cached at p{n}.treated.mp3.

    `audioplay_cfg` is {slug}/audioplay/manifest.yaml (Phase 3). When it
    carries an intro with text for this lang, chapter 1 gets the scripted
    opener rendered as a "p0" clip before its first paragraph:
    [pre_pause, intro, post_pause, p1, …]. The intro is voiced by the
    manifest's speaker (AudioplayNarrator) and is NOT part of the source
    text — the timing sidecar carries it as n=0 / kind="intro" so players
    can skip or label it; there is no DOM paragraph to highlight.
    """
    sidecar = load_sidecar(slug, chap, lang)
    if not sidecar or (variant == 'cites' and not any(e.get('cited') for e in sidecar.values())):
        return {'chars': 0, 'paragraphs': 0, 'skipped_paragraphs': 0,
                'cached_paragraphs': 0, 'new_paragraphs': 0,
                'duration_seconds': 0.0, 'estimated_cost': 0.0, 'new_chars': 0}
    ch_source = load_chapter(slug, chap)
    para_speakers = {str(p['n']): p.get('speaker', 'Narrator')
                     for p in ch_source['paragraphs']}
    # Per-paragraph `kind` (see docs Audio Play Cue Sheets). Absent = body.
    # Title  → longer lead-pause; the heading reads as a section break.
    # Continuation → no inter-paragraph silence; the split quotation flows
    # as a single utterance.
    para_kinds = {str(p['n']): p.get('kindByLang', {}).get(lang, p.get('kind', 'body'))
                  for p in ch_source['paragraphs']}

    treatments_cfg = treatments_cfg or {}
    model = voices_cfg.get('model', 'eleven_multilingual_v2')
    # Per-language model override (e.g. Hebrew needs eleven_v3; the default
    # multilingual_v2 has no Hebrew). Falls back to the global model.
    model = voices_cfg.get('models', {}).get(lang, model)
    pause_default_ms = voices_cfg.get('pause_ms_between_paragraphs', 600)
    pause_speaker_ms = voices_cfg.get('pause_ms_between_speakers', 900)
    pause_title_ms = voices_cfg.get('pause_ms_before_title', 1500)
    pause_cite_ms = voices_cfg.get('pause_ms_around_citation', 450)
    cite_speaker = voices_cfg.get('citation_speaker', 'AudioplayNarrator')
    use_ssml = voices_cfg.get('use_ssml_phoneme', True)

    # Iterate paragraphs in order
    pieces = []                    # list of (Path, duration_s) for final concat
    paragraph_timings = []         # for the timing sidecar
    chars_total = 0
    new_chars = 0
    new_paragraphs = 0
    cached_paragraphs = 0
    skipped_paragraphs = 0
    prev_speaker = None
    running_t = 0.0
    suppress_next_auto_pause = False

    # --- Audio Play Intro (Phase 3) — chapter 1 only ---
    intro_cfg = (audioplay_cfg or {}).get('intro') or {}
    intro_text = (intro_cfg.get('text') or {}).get(lang, '').strip()
    if chap == 1 and intro_text:
        intro_speaker = intro_cfg.get('speaker', 'AudioplayNarrator')
        intro_pre_ms = intro_cfg.get('pre_pause_ms', 1000)
        intro_post_ms = intro_cfg.get('post_pause_ms', 2000)
        try:
            intro_voice, intro_settings = resolve_voice(voices_cfg, intro_speaker, lang)
        except ValueError as e:
            if not dry_run:
                print(f'  ERROR intro: {e}', file=sys.stderr)
                return {'chars': 0, 'error': str(e)}
            intro_voice, intro_settings = '<unset>', {
                'stability': 0.5, 'similarity_boost': 0.75, 'style': 0.0,
                'use_speaker_boost': True}
        intro_api_text = apply_ssml(intro_text, lang) if use_ssml else apply_fallback(intro_text, lang)
        intro_key = cache_key(intro_api_text, intro_voice, intro_settings, model)
        intro_path = paragraph_audio_path(slug, lang, chap, 0)
        intro_meta_path = paragraph_meta_path(slug, lang, chap, 0)
        intro_align_path = paragraph_alignment_path(slug, lang, chap, 0)
        intro_cached = False
        if intro_meta_path.exists() and intro_path.exists():
            try:
                old = json.loads(intro_meta_path.read_text())
                intro_cached = old.get('key') == intro_key
            except json.JSONDecodeError:
                pass
        chars_total += len(intro_api_text)
        if dry_run and not intro_cached:
            intro_cached = (str(intro_path), intro_key) in DRY_RUN_COUNTED
            DRY_RUN_COUNTED.add((str(intro_path), intro_key))
        if intro_cached:
            cached_paragraphs += 1
        else:
            new_paragraphs += 1
            if not dry_run:
                if not api_key:
                    print('  ERROR intro: ELEVENLABS_API_KEY not set', file=sys.stderr)
                    return {'chars': chars_total, 'error': 'API key not set'}
                print(f'  ch{chap} p0/intro [{intro_speaker}] ({len(intro_api_text)} chars) → API (ts) …')
                audio_bytes, alignment = call_elevenlabs(
                    intro_api_text, intro_voice, intro_settings, model, api_key)
                intro_path.parent.mkdir(parents=True, exist_ok=True)
                intro_path.write_bytes(audio_bytes)
                intro_align_path.write_text(json.dumps(alignment, ensure_ascii=False))
                intro_meta_path.write_text(json.dumps({
                    'key': intro_key, 'speaker': intro_speaker,
                    'voice_id': intro_voice, 'chars': len(intro_api_text),
                    'model': model, 'endpoint': 'with-timestamps',
                    'api_text': intro_api_text,
                }, indent=2))
        if not dry_run and intro_path.exists():
            # Pre-pause → intro → post-pause. The first real paragraph
            # then suppresses its automatic speaker-change pause so the
            # gap before p1 is exactly post_pause_ms.
            pre_silence = WORK / 'silence' / f'{intro_pre_ms}ms.mp3'
            if not pre_silence.exists():
                ffmpeg_silence(pre_silence, intro_pre_ms / 1000.0)
            pre_piece, pre_duration = prepare_concat_piece(pre_silence)
            pieces.append(pre_piece)
            running_t += pre_duration
            intro_duration = ffprobe_duration(intro_path)
            intro_entry = {
                'n': 0, 'speaker': intro_speaker, 'kind': 'intro',
                'start': round(running_t, 3),
                'end': round(running_t + intro_duration, 3),
            }
            if intro_align_path.exists():
                try:
                    alignment = json.loads(intro_align_path.read_text())
                    words = group_chars_to_words(alignment, running_t)
                    words = relabel_to_display(words, lang, intro_text)
                    if words:
                        intro_entry['words'] = words
                except (json.JSONDecodeError, KeyError):
                    pass
            # Normalize the intro to the same loudness as the body, else the
            # 56s "voice of the site" preface sits ~10 dB under the narration
            # and the jump into chapter 1 is jarring. Duration-preserving.
            intro_piece = intro_path
            intro_eff = ','.join(
                f for f in (treatment_filter(treatments_cfg, intro_speaker), normalize_filter) if f
            )
            if intro_eff:
                intro_treated = intro_path.with_name(intro_path.stem + '.treated.mp3')
                intro_treated_meta = intro_treated.with_suffix('.meta.json')
                itk = treatment_cache_key(intro_eff)
                intro_treated_cached = False
                if intro_treated.exists() and intro_treated_meta.exists():
                    try:
                        im = json.loads(intro_treated_meta.read_text())
                        intro_treated_cached = (im.get('treatment_key') == itk
                                                and im.get('source_key') == intro_key)
                    except json.JSONDecodeError:
                        pass
                if not intro_treated_cached:
                    print(f'    treating intro [{intro_speaker}]: {intro_eff[:60]}…')
                    apply_treatment(intro_path, intro_treated, intro_eff)
                    intro_treated_meta.write_text(json.dumps({
                        'treatment_key': itk, 'source_key': intro_key,
                        'speaker': intro_speaker, 'filter': intro_eff,
                    }, indent=2))
                intro_piece = intro_treated
            intro_piece, intro_duration = prepare_concat_piece(intro_piece)
            intro_entry['end'] = round(running_t + intro_duration, 3)
            pieces.append(intro_piece)
            running_t += intro_duration
            paragraph_timings.append(intro_entry)
            post_silence = WORK / 'silence' / f'{intro_post_ms}ms.mp3'
            if not post_silence.exists():
                ffmpeg_silence(post_silence, intro_post_ms / 1000.0)
            post_piece, post_duration = prepare_concat_piece(post_silence)
            pieces.append(post_piece)
            running_t += post_duration
            suppress_next_auto_pause = True
            prev_speaker = intro_speaker

    para_keys = sorted(sidecar.keys(), key=int)

    for pn_str in para_keys:
        entry = sidecar[pn_str]
        if entry.get('skip'):
            skipped_paragraphs += 1
            continue
        text = entry.get('text', '')
        if not text.strip():
            skipped_paragraphs += 1
            continue
        pn = int(pn_str)
        unit_speaker = para_speakers.get(pn_str, 'Narrator')
        # A unit with `parts` (paragraphs inside one address) is voiced part
        # by part, each in its own speaker's voice; the sidecar carries the
        # normalised text of each part. One timing entry covers the unit,
        # with a `parts` list of sub-ranges.
        if entry.get('parts'):
            segments = [(pt['text'], pt.get('speaker', unit_speaker), f'.k{k + 1}', k, False)
                        for k, pt in enumerate(entry['parts']) if pt.get('text', '').strip()]
        else:
            segments = [(text, unit_speaker, '', None, False)]
        n_text_segments = len(segments)
        if variant == 'cites' and entry.get('cited'):
            # The citation version: text pieces in the plain version's
            # clips where the text is the same, split pieces as .c{i},
            # citation clips as .q{i}.
            plain = segments
            segments, used, ci, qi = [], set(), 0, 0
            for piece in entry['cited']:
                if 'cite' in piece:
                    qi += 1
                    segments.append((piece['cite'], cite_speaker, f'.q{qi}', None, True))
                    continue
                suffix = next((sfx for t, spk, sfx, _, _ in plain
                               if t == piece['text'] and spk == piece['speaker'] and sfx not in used), None)
                if suffix is None:
                    ci += 1
                    suffix = f'.c{ci}'
                used.add(suffix)
                part = piece.get('part') if n_text_segments > 1 else None
                segments.append((piece['text'], piece['speaker'], suffix, part, False))
        # A restored edition heading (`headingBefore`, founder ruling
        # 2026-12-12) is read by the Narrator before the unit, after the
        # long title pause. It belongs to the unit's time range but keeps
        # its own `heading` span and contributes no words, so the reader's
        # word highlighting still matches the paragraph on screen.
        has_heading = bool(entry.get('heading', '').strip())
        if has_heading:
            segments.insert(0, (entry['heading'], 'Narrator', '.h', None, False))
        unit_entry = None
        prev_is_cite = False
        prev_text_seg = None   # (text, part_idx) of the last text piece read
        for seg_i, (text, speaker, seg_suffix, part_idx, is_cite) in enumerate(segments):
            is_heading = has_heading and seg_i == 0

            try:
                voice_id, settings = resolve_voice(voices_cfg, speaker, lang)
            except ValueError as e:
                if dry_run:
                    # Allow cost estimation without voices set — use placeholders
                    voice_id = '<unset>'
                    settings = {'stability': 0.5, 'similarity_boost': 0.75, 'style': 0.0,
                                'use_speaker_boost': True}
                else:
                    print(f'  ERROR ch{chap} p{pn}: {e}', file=sys.stderr)
                    return {'chars': chars_total, 'paragraphs': 0, 'skipped_paragraphs': skipped_paragraphs,
                            'cached_paragraphs': cached_paragraphs, 'new_paragraphs': new_paragraphs,
                            'duration_seconds': 0.0, 'estimated_cost': 0.0,
                            'error': str(e)}

            # Apply lexicon pronunciation. SSML <phoneme> only works on ElevenLabs'
            # English-only models; the multilingual model silently DROPS phoneme-
            # tagged words (that's why names like Raël/Yahweh weren't voiced). With
            # SSML off we substitute the lexicon's fallback respellings, which work
            # on any model.
            api_text = apply_ssml(text, lang) if use_ssml else apply_fallback(text, lang)
            key = cache_key(api_text, voice_id, settings, model)

            para_path = paragraph_audio_path(slug, lang, chap, pn, seg_suffix)
            meta_path = paragraph_meta_path(slug, lang, chap, pn, seg_suffix)
            align_path = paragraph_alignment_path(slug, lang, chap, pn, seg_suffix)

            # Cache check: key match + audio present + alignment present (v2).
            # Paragraphs cached under v1 (no alignment.json) will re-call the
            # API to pick up word timings.
            cached = False
            if meta_path.exists() and para_path.exists() and align_path.exists():
                try:
                    old_meta = json.loads(meta_path.read_text())
                    if old_meta.get('key') == key and old_meta.get('endpoint') == 'with-timestamps':
                        cached = True
                except json.JSONDecodeError:
                    pass

            chars_total += len(api_text)
            if dry_run and not cached:
                cached = (str(para_path), key) in DRY_RUN_COUNTED
                DRY_RUN_COUNTED.add((str(para_path), key))

            if cached:
                cached_paragraphs += 1
            else:
                new_paragraphs += 1
                new_chars += len(api_text)
                if dry_run:
                    # Don't call the API; estimate based on character count
                    pass
                else:
                    if not api_key:
                        print(f'  ERROR ch{chap} p{pn}: ELEVENLABS_API_KEY not set', file=sys.stderr)
                        return {'chars': chars_total, 'error': 'API key not set'}
                    print(f'  ch{chap} p{pn} [{speaker}] ({len(api_text)} chars) → API (ts) …')
                    audio_bytes, alignment = call_elevenlabs(api_text, voice_id, settings, model, api_key)
                    para_path.parent.mkdir(parents=True, exist_ok=True)
                    para_path.write_bytes(audio_bytes)
                    align_path.write_text(json.dumps(alignment, ensure_ascii=False))
                    meta_path.write_text(json.dumps({
                        'key': key, 'speaker': speaker, 'voice_id': voice_id,
                        'chars': len(api_text), 'model': model,
                        'endpoint': 'with-timestamps',
                        'api_text': api_text,
                    }, indent=2))

            # For dry-run, skip duration measurement (no audio file).
            if not dry_run and para_path.exists():
                # v3: per-speaker treatment (if treatments.yaml provides one).
                # Treated file is cached at p{n}.treated.mp3 keyed by the
                # filter-chain hash, so a treatments.yaml edit invalidates only
                # the affected speaker's treated cache.
                # Per-speaker EQ/reverb, then global loudness normalization so
                # every paragraph sits at the same perceived level (fixes the
                # whisper/shout swings from per-call TTS loudness variation).
                filter_str = treatment_filter(treatments_cfg, speaker)
                eff_filter = ','.join(f for f in (filter_str, normalize_filter) if f)
                treated_path = paragraph_treated_path(slug, lang, chap, pn, seg_suffix)
                treated_meta_path = treated_path.with_suffix('.meta.json')
                piece_path = para_path  # default: untreated
                if eff_filter:
                    tk = treatment_cache_key(eff_filter)
                    # The treated cache must be keyed on BOTH the filter chain
                    # AND the source audio's cache key. Keying on the filter
                    # alone caused the Phoenix-recast bug: a voice swap
                    # re-rendered the raw p{n}.mp3 but the stale treated file
                    # (old voice) still matched and got concatenated.
                    treated_cached = False
                    if treated_path.exists() and treated_meta_path.exists():
                        try:
                            tmeta = json.loads(treated_meta_path.read_text())
                            if tmeta.get('treatment_key') == tk and tmeta.get('source_key') == key:
                                treated_cached = True
                        except json.JSONDecodeError:
                            pass
                    if not treated_cached:
                        print(f'    treating ch{chap} p{pn} [{speaker}]: {eff_filter[:60]}…')
                        apply_treatment(para_path, treated_path, eff_filter)
                        treated_meta_path.write_text(json.dumps({
                            'treatment_key': tk, 'source_key': key, 'speaker': speaker,
                            'filter': eff_filter,
                        }, indent=2))
                    piece_path = treated_path
                piece_path, duration = prepare_concat_piece(piece_path)
                # Insert silence before this paragraph (except first). Kind
                # overrides the speaker-aware default:
                #   - continuation: zero silence (TTS-concat with previous)
                #   - title:        longer lead-pause (section break)
                #   - body:         speaker change → pause_speaker_ms,
                #                   same speaker → pause_default_ms
                unit_kind = para_kinds.get(pn_str, 'body')
                if is_heading:
                    kind = 'title'
                elif seg_i == (1 if has_heading else 0):
                    kind = 'body' if has_heading else unit_kind
                else:
                    kind = 'body'
                if suppress_next_auto_pause:
                    # The intro's post_pause already provided the gap.
                    suppress_next_auto_pause = False
                elif pieces and kind != 'continuation':
                    if kind == 'title':
                        pause_ms = pause_title_ms
                    elif is_cite or prev_is_cite:
                        pause_ms = pause_cite_ms
                    else:
                        pause_ms = pause_speaker_ms if speaker != prev_speaker else pause_default_ms
                    silence_path = WORK / 'silence' / f'{pause_ms}ms.mp3'
                    if not silence_path.exists():
                        ffmpeg_silence(silence_path, pause_ms / 1000.0)
                    silence_piece, silence_duration = prepare_concat_piece(silence_path)
                    pieces.append(silence_piece)
                    running_t += silence_duration
                pieces.append(piece_path)
                # Load alignment (if present) and group into words at the
                # chapter offset. Silence pauses already advanced running_t.
                words = []
                if align_path.exists() and not is_cite:
                    try:
                        alignment = json.loads(align_path.read_text())
                        words = group_chars_to_words(alignment, running_t)
                        words = relabel_to_display(words, lang, text)
                    except (json.JSONDecodeError, KeyError):
                        pass
                if unit_entry is None:
                    unit_entry = {'n': pn, 'speaker': unit_speaker,
                                  'start': round(running_t, 3)}
                    if unit_kind != 'body':
                        unit_entry['kind'] = unit_kind
                    paragraph_timings.append(unit_entry)
                unit_entry['end'] = round(running_t + duration, 3)
                if is_heading:
                    unit_entry['heading'] = {'start': round(running_t, 3),
                                             'end': round(running_t + duration, 3)}
                    running_t += duration
                    prev_speaker = speaker
                    continue
                if is_cite:
                    # a citation: its own span, no words (the reader shows
                    # the mark as a reference, outside the word spans)
                    unit_entry.setdefault('cites', []).append({
                        'start': round(running_t, 3), 'end': round(running_t + duration, 3)})
                    running_t += duration
                    prev_speaker = speaker
                    prev_is_cite = True
                    continue
                prev_is_cite = False
                if words:
                    unit_words = unit_entry.setdefault('words', [])
                    # A citation that splits the text mid-word (CJK, where a
                    # "word" is a run without spaces) would leave the two
                    # halves as two words, and the reader would lose word
                    # highlighting; rejoin them so both versions carry the
                    # same words as the plain one.
                    if (variant == 'cites' and unit_words and prev_text_seg
                            and prev_text_seg[1] == part_idx
                            and splits_a_word(prev_text_seg[0], text, entry)):
                        first = words.pop(0)
                        unit_words[-1] = {**unit_words[-1], 'w': unit_words[-1]['w'] + first['w'],
                                          'end': first['end']}
                    unit_words.extend(words)
                prev_text_seg = (text, part_idx)
                if part_idx is not None:
                    parts_t = unit_entry.setdefault('parts', [])
                    if parts_t and parts_t[-1].get('_k') == part_idx:
                        parts_t[-1]['end'] = round(running_t + duration, 3)
                    else:
                        parts_t.append({'_k': part_idx, 'speaker': speaker,
                                        'start': round(running_t, 3),
                                        'end': round(running_t + duration, 3)})
                running_t += duration
                prev_speaker = speaker

    cost = (chars_total / 1000.0) * price_per_1k

    for paragraph in paragraph_timings:
        for part in paragraph.get('parts', []):
            part.pop('_k', None)

    if dry_run or not pieces:
        return {
            'new_chars': new_chars,
            'chars': chars_total, 'paragraphs': len(para_keys) - skipped_paragraphs,
            'skipped_paragraphs': skipped_paragraphs,
            'cached_paragraphs': cached_paragraphs, 'new_paragraphs': new_paragraphs,
            'duration_seconds': running_t, 'estimated_cost': cost,
        }

    # Every piece is now decoded PCM at 44.1 kHz mono. Encode the complete
    # chapter once; timeline offsets use these exact same playable samples.
    stem = f'c{chap}' + ('.cites' if variant == 'cites' else '')
    chapter_mp3 = ASSETS_AUDIO / lang / slug / f'{stem}.mp3'
    chapter_timing = ASSETS_AUDIO / lang / slug / f'{stem}.timing.json'
    for paragraph in paragraph_timings:
        bound_word_timings(paragraph)
    ffmpeg_concat(pieces, chapter_mp3, reencode=True)
    chapter_timing.parent.mkdir(parents=True, exist_ok=True)
    chapter_timing.write_text(json.dumps({
        'book': slug, 'lang': lang, 'chapter': chap,
        **({'variant': 'cites'} if variant == 'cites' else {}),
        'duration_seconds': round(running_t, 3),
        'paragraphs': paragraph_timings,
    }, ensure_ascii=False, indent=2) + '\n')

    return {
        'new_chars': new_chars,
        'chars': chars_total, 'paragraphs': len(paragraph_timings),
        'skipped_paragraphs': skipped_paragraphs,
        'cached_paragraphs': cached_paragraphs, 'new_paragraphs': new_paragraphs,
        'duration_seconds': running_t, 'estimated_cost': cost,
        'chapter_mp3': str(chapter_mp3.relative_to(LIB.parent)),
    }


def _asset_version(path: Path) -> str:
    """Short content hash for cache-busting a media URL.

    Media files (mp3/opus/ambient) keep stable filenames but are
    re-rendered in place. The CDN serves them `immutable` (see
    assets.wheelofheaven.world/_headers), so a re-render under the same
    name would otherwise be pinned in browser/edge caches for a year and
    drift out of sync with the regenerated timing sidecar. Appending
    `?v=<hash>` to the manifest URL gives each render a distinct cache key
    while keeping the immutable header (Cloudflare keys its cache on the
    full URL including query string). Returns '' if the file is missing.
    """
    if not path.exists():
        return ''
    return hashlib.sha256(path.read_bytes()).hexdigest()[:12]


def update_book_manifest(slug: str, lang: str, voices_cfg: dict):
    """Update audio/{lang}/{slug}/manifest.json listing available chapters.

    Probes for sibling Opus files (`c{N}.opus`) produced by
    `transcode_audio.py` and emits a `formats[]` array per chapter when
    Opus is present. Player picks Opus first when supported and falls
    back to the MP3 when it fits the asset host's 25 MiB file limit.
    `audio_url` uses the available format for legacy players.

    Media URLs carry a `?v=<content-hash>` cache-buster (see
    _asset_version); the timing/manifest JSON stay unhashed and revalidate.
    """
    book_dir = ASSETS_AUDIO / lang / slug

    def media_url(name: str) -> str:
        """Relative media URL with a content-hash cache-buster."""
        ver = _asset_version(book_dir / name)
        url = f'audio/{lang}/{slug}/{name}'
        return f'{url}?v={ver}' if ver else url
    if not book_dir.exists():
        return
    # Load source chapter JSONs once so we can pull `title` for the
    # manifest's chapter entries — the player uses it for the chapter
    # jump overlay (v4.3). Tolerate missing files (no title shown).
    chapter_titles = {}
    src_root = LIB / slug
    for src in src_root.glob('chapter-*.json'):
        try:
            n = int(src.stem.split('-')[1])
            data = json.loads(src.read_text())
            # Prefer the translated title for the requested language; fall
            # back to the source-language title only if no translation
            # exists. The chapter JSON shape is:
            #   {title: <source-lang>, i18n: {en: ..., fr: ...}}
            i18n_titles = data.get('i18n', {})
            t = ''
            if isinstance(i18n_titles, dict):
                # i18n can be a flat {lang: title} or a nested structure;
                # take whichever string matches the lang key.
                cand = i18n_titles.get(lang)
                if isinstance(cand, str):
                    t = cand
            if not t:
                t = data.get('title', '') or ''
            t = t.strip()
            if t:
                chapter_titles[n] = t
        except (ValueError, json.JSONDecodeError):
            continue

    def version_entry(stem: str) -> dict | None:
        """Media entry for one recorded version of a chapter (c{N} or
        c{N}.cites), or None when it is not ready to ship."""
        timing = json.loads((book_dir / f'{stem}.timing.json').read_text())
        mp3_name = f'{stem}.mp3'
        opus_name = f'{stem}.opus'
        mp3_path = book_dir / mp3_name
        opus_path = book_dir / opus_name
        # Long MP3 masters can remain in local storage without being shipped.
        # Never advertise them when they exceed the existing host file limit.
        mp3_available = mp3_path.exists() and mp3_path.stat().st_size <= 25 * 1024 * 1024
        formats = []
        if opus_path.exists():
            formats.append({
                'type': 'audio/ogg; codecs=opus',
                'url': media_url(opus_name),
            })
        if mp3_available:
            formats.append({
                'type': 'audio/mpeg',
                'url': media_url(mp3_name),
            })
        if not formats:
            # The Opus transcode may still be pending for a long MP3 master.
            return None
        # audio_url is the legacy single-URL fallback for players that
        # don't read formats[]. Prefer MP3 (universal compat) when it
        # exists; fall back to Opus if it doesn't (e.g. when MP3 was
        # dropped because it exceeded Cloudflare Pages' 25 MiB per-file
        # cap — happens on very long chapters at 128k mono).
        legacy_url = media_url(mp3_name if mp3_available else opus_name)
        entry = {
            'audio_url': legacy_url,
            'timing_url': f'audio/{lang}/{slug}/{stem}.timing.json',
            'duration_seconds': timing['duration_seconds'],
            'paragraph_count': len(timing['paragraphs']),
            'formats': formats,
        }
        # v4 — ambient track produced by generate_ambient.py from scenes.yaml
        # + paragraph scene tags. Sibling file if present; omitted from
        # manifest otherwise.
        ambient_name = f'{stem}.ambient.opus'
        if (book_dir / ambient_name).exists():
            entry['ambient_url'] = media_url(ambient_name)
        return entry

    chapters = []
    plain_timings = [p for p in book_dir.glob('c*.timing.json') if '.cites.' not in p.name]
    for timing_path in sorted(plain_timings, key=lambda p: int(p.name.split('.')[0][1:])):
        chap_n = int(timing_path.name.split('.')[0][1:])
        entry = version_entry(f'c{chap_n}')
        if entry is None:
            continue
        chap_entry = {'n': chap_n, **entry}
        if chap_n in chapter_titles:
            chap_entry['title'] = chapter_titles[chap_n]
        # The citation version (citations read aloud), when the chapter
        # has citations; the player offers it as a listener setting.
        if (book_dir / f'c{chap_n}.cites.timing.json').exists():
            cites_entry = version_entry(f'c{chap_n}.cites')
            if cites_entry:
                chap_entry['cites'] = cites_entry
        chapters.append(chap_entry)
    manifest = {
        'book': slug, 'lang': lang,
        'model': voices_cfg.get('model'),
        'timing_version': 2,
        'chapters': chapters,
    }
    (book_dir / 'manifest.json').write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + '\n')


# ===== CLI =====

def main():
    ap = argparse.ArgumentParser(formatter_class=argparse.RawDescriptionHelpFormatter,
                                 description=__doc__)
    ap.add_argument('--slug', required=True, help='Book slug')
    ap.add_argument('--lang', required=True, help='Language code (en, fr, …)')
    ap.add_argument('--chapter', type=int, help='Single chapter (default: all chapters in book)')
    ap.add_argument('--dry-run', action='store_true', help='Report cost without API calls')
    ap.add_argument('--cached-only', action='store_true',
                    help='Rebuild from paid narration cache; abort instead of synthesizing missing clips')
    ap.add_argument('--variant', choices=['both', 'plain', 'cites'], default='both',
                    help='Chapter versions to build: plain (citations not read), cites '
                         '(citations read aloud), or both (default)')
    ap.add_argument('--price-per-1k', type=float, default=0.30,
                    help='ElevenLabs price per 1k characters (default 0.30 for creator tier)')
    args = ap.parse_args()

    voices_cfg = load_voices_config()
    treatments_cfg = load_treatments_config()
    normalize_filter = load_normalize_filter()
    api_key = '' if args.cached_only else os.environ.get('ELEVENLABS_API_KEY')
    if not api_key and not args.dry_run and not args.cached_only:
        print('ELEVENLABS_API_KEY env var not set. Use --dry-run to estimate cost without an API key.',
              file=sys.stderr)
        sys.exit(1)

    meta = json.loads((LIB / args.slug / '_meta.json').read_text())
    # Published chapters come from chapterFiles (LWTE 1 and 4 are kept in
    # the data but unpublished); chapterCount is only the fallback.
    chapters = [args.chapter] if args.chapter else (
        [int(c['n']) for c in meta.get('chapterFiles', [])]
        or list(range(1, meta['chapterCount'] + 1)))

    print(f'Book: {args.slug} | Lang: {args.lang} | Chapters: {chapters}')
    print(f'Model: {voices_cfg.get("model")} | Dry-run: {args.dry_run}')
    if treatments_cfg:
        treated_speakers = [s for s, cfg in treatments_cfg.items() if (cfg or {}).get('filter')]
        print(f'Treatments: {", ".join(treated_speakers) or "none"}')
    print(f'Normalize: {normalize_filter or "off"}')
    print()

    grand_chars = 0
    grand_duration = 0.0
    grand_cost = 0.0
    grand_new = 0
    grand_cached = 0
    grand_new_chars = 0
    variants = ['plain', 'cites'] if args.variant == 'both' else [args.variant]

    audioplay_cfg = load_audioplay_manifest(args.slug)
    if audioplay_cfg.get('intro'):
        langs_with_intro = sorted((audioplay_cfg['intro'].get('text') or {}).keys())
        print(f'audioplay manifest: intro present (langs: {", ".join(langs_with_intro)})')

    for chap, variant in [(c, v) for c in chapters for v in variants]:
        print(f'=== Chapter {chap}{" (citations read)" if variant == "cites" else ""} ===')
        stats = generate_chapter(args.slug, chap, args.lang, voices_cfg, api_key,
                                 dry_run=args.dry_run, price_per_1k=args.price_per_1k,
                                 treatments_cfg=treatments_cfg,
                                 normalize_filter=normalize_filter,
                                 audioplay_cfg=audioplay_cfg,
                                 variant=variant)
        if variant == 'cites' and not stats['chars']:
            print('  no citations in this chapter')
            print()
            continue
        if 'error' in stats:
            print(f'  ABORTED: {stats["error"]}')
            sys.exit(1)
        print(f'  paragraphs: {stats["paragraphs"]} '
              f'(new: {stats["new_paragraphs"]}, cached: {stats["cached_paragraphs"]}, '
              f'skipped: {stats["skipped_paragraphs"]})')
        print(f'  chars: {stats["chars"]:,}  cost est: ${stats["estimated_cost"]:.2f}')
        if not args.dry_run:
            mins = stats["duration_seconds"] / 60
            print(f'  duration: {mins:.1f} min  → {stats.get("chapter_mp3", "n/a")}')
        grand_chars += stats['chars']
        grand_duration += stats['duration_seconds']
        grand_cost += stats['estimated_cost']
        grand_new += stats['new_paragraphs']
        grand_cached += stats['cached_paragraphs']
        grand_new_chars += stats.get('new_chars', 0)
        print()

    # Cached narration can still produce a different chapter: continuation
    # tags change inserted pauses and therefore timing and media hashes.
    if not args.dry_run and grand_duration > 0:
        update_book_manifest(args.slug, args.lang, voices_cfg)

    print('=' * 60)
    print(f'TOTAL: {grand_chars:,} chars  •  est cost: ${grand_cost:.2f}  '
          f'•  duration: {grand_duration/60:.1f} min')
    print(f'       {grand_new} new paragraphs ({grand_new_chars:,} chars to synthesize), '
          f'{grand_cached} from cache')


if __name__ == '__main__':
    main()
