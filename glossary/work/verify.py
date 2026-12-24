import json, glob, re
E=[json.load(open(p)) for p in sorted(glob.glob('entries/*.json'))]
lst=open('/workspace/notes/athena/proposals/2026-12-09-bible-grill-glossary/glossary-30-terms.md').read()
terms=re.findall(r'^\d+\. \*\*(.+?)\*\*: (.+)$', lst, re.M)
print('list terms', len(terms))
diff=[(e['n'], e['term'], t[0], e['meaning']==t[1]) for e,t in zip(E,terms) if e['term']!=t[0] or e['meaning']!=t[1]]
print('order/meaning differences vs Jose list:', diff)
print('entries', len(E), 'pictures', len(glob.glob('pictures/*.jpg')))
page=open('page/glossary.html').read()
print('page cards', len(re.findall(r'<article id=', page)), 'img links', len(re.findall(r'<img src="\.\./pictures/', page)))
kinds={}
for e in E: kinds[e['picture_kind']]=kinds.get(e['picture_kind'],0)+1
print('picture kinds', kinds)
