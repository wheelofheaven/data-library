"""Citation marks as metadata (founder ruling 2026-12-12).

A unit's `cites` list holds the scripture references the edition prints
after (or inside) a quotation, e.g. "(Sophonie, I-10)". They are not part
of the prose: the reader shows them as references, and the audio reads
them only in the citation version of a chapter. This module turns one
`cites` entry into the words a voice says, in each site language.

    "cites": [{
      "ref": [{"book": "Zephaniah", "chapter": 1, "verses": ["10"]}],
      "label": {"fr": "Sophonie, I-10", ...},   # as printed, no brackets
      "at": {"fr": 57, ...}                      # absent = end of the text
    }]
"""

LANGS = ['fr', 'en', 'de', 'es', 'ru', 'ja', 'ko', 'zh', 'zh-Hant', 'he']

# Spoken book names. The names follow each language's printed labels
# (the translators' choice); numbered books are spelt out as read aloud.
BOOK_NAMES = {
    'Genesis': ['Genèse', 'Genesis', 'Genesis', 'Génesis', 'Бытие', '創世記', '창세기', '创世记', '創世記', 'בראשית'],
    'Exodus': ['Exode', 'Exodus', 'Exodus', 'Éxodo', 'Исход', '出エジプト記', '출애굽기', '出埃及记', '出埃及記', 'שמות'],
    'Leviticus': ['Lévitique', 'Leviticus', 'Levitikus', 'Levítico', 'Левит', 'レビ記', '레위기', '利未记', '利未記', 'ויקרא'],
    'Numbers': ['Nombres', 'Numbers', 'Numeri', 'Números', 'Числа', '民数記', '민수기', '民数记', '民數記', 'במדבר'],
    'Deuteronomy': ['Deutéronome', 'Deuteronomy', 'Deuteronomium', 'Deuteronomio', 'Второзаконие', '申命記', '신명기', '申命记', '申命記', 'דברים'],
    'Joshua': ['Josué', 'Joshua', 'Josua', 'Josué', 'Иисус Навин', 'ヨシュア記', '여호수아', '约书亚记', '約書亞記', 'יהושע'],
    'Judges': ['Juges', 'Judges', 'Richter', 'Jueces', 'Книга Судей', '士師記', '사사기', '士师记', '士師記', 'שופטים'],
    '1 Samuel': ['Premier livre de Samuel', 'First Samuel', 'Erstes Buch Samuel', 'Primer libro de Samuel', 'Первая книга Царств', 'サムエル記上', '사무엘상', '撒母耳记上', '撒母耳記上', 'שמואל א'],
    '2 Samuel': ['Deuxième livre de Samuel', 'Second Samuel', 'Zweites Buch Samuel', 'Segundo libro de Samuel', 'Вторая книга Царств', 'サムエル記下', '사무엘하', '撒母耳记下', '撒母耳記下', 'שמואל ב'],
    '1 Kings': ['Premier livre des Rois', 'First Kings', 'Erstes Buch der Könige', 'Primer libro de los Reyes', 'Третья книга Царств', '列王記上', '열왕기상', '列王纪上', '列王紀上', 'מלכים א'],
    '2 Kings': ['Deuxième livre des Rois', 'Second Kings', 'Zweites Buch der Könige', 'Segundo libro de los Reyes', 'Четвёртая книга Царств', '列王記下', '열왕기하', '列王纪下', '列王紀下', 'מלכים ב'],
    'Job': ['Job', 'Job', 'Hiob', 'Job', 'Иов', 'ヨブ記', '욥기', '约伯记', '約伯記', 'איוב'],
    'Psalms': ['Psaumes', 'Psalms', 'Psalmen', 'Salmos', 'Псалтирь', '詩篇', '시편', '诗篇', '詩篇', 'תהילים'],
    'Proverbs': ['Proverbes', 'Proverbs', 'Sprüche', 'Proverbios', 'Притчи', '箴言', '잠언', '箴言', '箴言', 'משלי'],
    'Ecclesiastes': ['L’Ecclésiaste', 'Ecclesiastes', 'Der Prediger', 'El Eclesiastés', 'Екклесиаст', '伝道の書', '전도서', '传道书', '傳道書', 'קהלת'],
    'Isaiah': ['Isaïe', 'Isaiah', 'Jesaja', 'Isaías', 'Исаия', 'イザヤ書', '이사야', '以赛亚书', '以賽亞書', 'ישעיהו'],
    'Jeremiah': ['Jérémie', 'Jeremiah', 'Jeremia', 'Jeremías', 'Иеремия', 'エレミヤ書', '예레미야', '耶利米书', '耶利米書', 'ירמיהו'],
    'Ezekiel': ['Ezéchiel', 'Ezekiel', 'Hesekiel', 'Ezequiel', 'Иезекииль', 'エゼキエル書', '에스겔', '以西结书', '以西結書', 'יחזקאל'],
    'Daniel': ['Daniel', 'Daniel', 'Daniel', 'Daniel', 'Даниил', 'ダニエル書', '다니엘', '但以理书', '但以理書', 'דניאל'],
    'Amos': ['Amos', 'Amos', 'Amos', 'Amós', 'Амос', 'アモス書', '아모스', '阿摩司书', '阿摩司書', 'עמוס'],
    'Jonah': ['Jonas', 'Jonah', 'Jona', 'Jonás', 'Иона', 'ヨナ書', '요나', '约拿书', '約拿書', 'יונה'],
    'Micah': ['Michée', 'Micah', 'Micha', 'Miqueas', 'Михей', 'ミカ書', '미가', '弥迦书', '彌迦書', 'מיכה'],
    'Zephaniah': ['Sophonie', 'Zephaniah', 'Zephanja', 'Sofonías', 'Софония', 'ゼパニヤ書', '스바냐', '西番雅书', '西番雅書', 'צפניה'],
    'Zechariah': ['Zacharie', 'Zechariah', 'Sacharja', 'Zacarías', 'Захария', 'ゼカリヤ書', '스가랴', '撒迦利亚书', '撒迦利亞書', 'זכריה'],
    'Tobit': ['Tobit', 'Tobit', 'Tobit', 'Tobías', 'Товит', 'トビト記', '토비트', '多比传', '多比傳', 'ספר טוביה'],
    'Wisdom of Solomon': ['La Sagesse de Salomon', 'The Wisdom of Solomon', 'Die Weisheit Salomos', 'La Sabiduría de Salomón', 'Премудрость Соломона', 'ソロモンの知恵', '솔로몬의 지혜', '所罗门智训', '所羅門智訓', 'חכמת שלמה'],
    'Matthew': ['Matthieu', 'Matthew', 'Matthäus', 'Mateo', 'Матфей', 'マタイ', '마태', '马太', '馬太', 'מתי'],
    'Mark': ['Marc', 'Mark', 'Markus', 'Marcos', 'Марк', 'マルコ', '마가', '马可', '馬可', 'מרקוס'],
    'Luke': ['Luc', 'Luke', 'Lukas', 'Lucas', 'Лука', 'ルカ', '누가', '路加', '路加', 'לוקס'],
    'Acts': ['Actes des apôtres', 'Acts of the Apostles', 'Apostelgeschichte', 'Hechos de los apóstoles', 'Деяния апостолов', '使徒行伝', '사도행전', '使徒行传', '使徒行傳', 'מעשי השליחים'],
    'Revelation': ['Apocalypse', 'Revelation', 'Offenbarung', 'Apocalipsis', 'Откровение', 'ヨハネの黙示録', '요한계시록', '启示录', '啟示錄', 'ההתגלות'],
    '1 Thessalonians': ['Première épître aux Thessaloniciens', 'First Thessalonians', 'Erster Thessalonicherbrief', 'Primera epístola a los Tesalonicenses', 'Первое послание к Фессалоникийцам', 'テサロニケの信徒への手紙一', '데살로니가전서', '帖撒罗尼迦前书', '帖撒羅尼迦前書', 'האיגרת הראשונה אל התסלוניקים'],
    'Quran': ['Le Coran', 'The Koran', 'Der Koran', 'El Corán', 'Коран', 'コーラン', '코란', '古兰经', '古蘭經', 'הקוראן'],
}

# (chapter word, chapter word for the Quran, verse, verses, range "to", list "and")
WORDS = {
    'fr': ('chapitre', 'sourate', 'verset', 'versets', 'à', 'et'),
    'en': ('chapter', 'sura', 'verse', 'verses', 'to', 'and'),
    'de': ('Kapitel', 'Sure', 'Vers', 'Verse', 'bis', 'und'),
    'es': ('capítulo', 'sura', 'versículo', 'versículos', 'a', 'y'),
    'ru': ('глава', 'сура', 'стих', 'стихи', 'по', 'и'),
    'he': ('פרק', 'סורה', 'פסוק', 'פסוקים', 'עד', 'ו'),
}


def _verses_west(verses, lang):
    _, _, one, many, to, and_ = WORDS[lang]
    items = []
    for v in verses:
        if '-' in v:
            a, b = v.split('-', 1)
            items.append(f'с {a} {to} {b}' if lang == 'ru' else f'{a} {to} {b}')
        else:
            items.append(v)
    plural = len(verses) > 1 or '-' in verses[0]
    if len(items) > 1:
        last = f' ו-{items[-1]}' if lang == 'he' else f' {and_} {items[-1]}'
        joined = ', '.join(items[:-1]) + last
    else:
        joined = items[0]
    return f'{many if plural else one} {joined}'


def _verses_cjk(verses, lang):
    sep = {'ja': 'と', 'ko': ', ', 'zh': '和', 'zh-Hant': '和'}[lang]
    unit = {'ja': '節', 'ko': '절', 'zh': '节', 'zh-Hant': '節'}[lang]
    items = []
    for v in verses:
        if '-' in v:
            a, b = v.split('-', 1)
            items.append({'ja': f'第{a}節から第{b}節', 'ko': f'{a}절부터 {b}절까지',
                          'zh': f'第{a}至{b}节', 'zh-Hant': f'第{a}至{b}節'}[lang])
        else:
            items.append(f'{v}{unit}' if lang == 'ko' else f'第{v}{unit}')
    return sep.join(items)


def speak_ref(ref, lang):
    book = BOOK_NAMES[ref['book']][LANGS.index(lang)]
    ch, verses = ref['chapter'], ref['verses']
    quran = ref['book'] == 'Quran'
    if lang in WORDS:
        chap_word = WORDS[lang][1 if quran else 0]
        return f'{book}, {chap_word} {ch}, {_verses_west(verses, lang)}'
    chap = {'ja': f'第{ch}章', 'ko': f'{ch}장', 'zh': f'第{ch}章', 'zh-Hant': f'第{ch}章'}[lang]
    return f'{book} {chap} {_verses_cjk(verses, lang)}'


def speak(cite, lang):
    """The words a voice says for one `cites` entry."""
    sep = '；' if lang in ('zh', 'zh-Hant') else ('、' if lang == 'ja' else '; ')
    return sep.join(speak_ref(r, lang) for r in cite['ref'])


def position(cite, lang, text):
    """Character offset in `text` where the mark stands (end if absent)."""
    return cite.get('at', {}).get(lang, len(text))
