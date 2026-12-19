import re,sys,glob,os,collections,html
for f in sorted(glob.glob(sys.argv[1]+'/*/*.xml')):
    s=open(f,encoding='utf-8').read()
    pubs=re.findall(r'<AO:TxtPubl(?: nr="([^"]*)")?>([^<]*)</AO:TxtPubl>',s)
    lnrs=[m.strip() for m in re.findall(r'<lb [^>]*lnr="([^"]*)"',s)]
    nrs=[int(x) for x in re.findall(r'<clb [^>]*nr="(\d+)"',s)]
    ids=[int(x) for x in re.findall(r'<clb id="(\d+)"',s)]
    cols=collections.Counter(re.sub(r'\s*\d+[′″‴]*$','',re.sub(r'^\{€[\d+]+\}\s*','',l.split('/')[-1])) for l in lnrs)
    gaps=[html.unescape(g) for g in re.findall(r'<gap[^>]*c="([^"]*)"',s)][:4]
    print(f"{os.path.basename(os.path.dirname(f))[8:]:9} {os.path.basename(f):18} {len(s)//1000:4}k lines {len(lnrs):4} nr {min(nrs) if nrs else '-'}-{max(nrs) if nrs else '-'} id {min(ids) if ids else '-'}-{max(ids) if ids else '-'} | pieces {[p[1] for p in pubs]} | cols {dict(cols)}")
