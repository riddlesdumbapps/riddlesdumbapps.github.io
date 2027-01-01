"""Old address: every page forwards to the same page at t9tools.github.io. Pictures and T9Tools.apk stay."""
import os,sys,shutil
src,out=sys.argv[1:3];NEW='https://t9tools.github.io/'
JS='location.replace("https://t9tools.github.io"+location.pathname+location.search+location.hash)'
def page(path):
    u=NEW+path
    return f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>T9Tools has moved</title><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="canonical" href="{u}"><script>{JS}</script><meta http-equiv="refresh" content="1;url={u}"><style>body{{margin:0;padding:24px;background:#ffc91f;color:#16140f;font:20px/1.4 sans-serif}}a{{color:inherit;font-weight:700}}</style></head><body><h1>T9Tools has moved</h1><p>The new address is <a href="{u}">t9tools.github.io</a>.</p></body></html>'
n=0
for r,_,fs in os.walk(src):
    for f in fs:
        p=os.path.relpath(os.path.join(r,f),src);o=os.path.join(out,p)
        if f.endswith('.html'):
            os.makedirs(os.path.dirname(o),exist_ok=True);q='' if p=='index.html' else p[:-10] if p.endswith('/index.html') else p[:-5]
            open(o,'w').write(page(q));n+=1
        elif p.startswith('img/') or f in('T9Tools.apk','.nojekyll'):
            os.makedirs(os.path.dirname(o),exist_ok=True);shutil.copy(os.path.join(r,f),o)
open(os.path.join(out,'404.html'),'w').write(page(''))
print(n,'pages forward')
