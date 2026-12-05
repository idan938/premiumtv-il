import json,re,os,hashlib
out='dist'
items=[];L=open('channels.m3u',encoding='utf8').read().split('\n')
for i,l in enumerate(L):
    if l.startswith('#EXTINF'):
        n=l.split(',',1)[1].strip(); u=L[i+1].strip()
        g=re.search(r'group-title="([^"]*)"',l); lg=re.search(r'tvg-logo="([^"]*)"',l)
        items.append(dict(id='pretv_'+hashlib.md5(u.encode()).hexdigest()[:10],name=n,url=u,genre=g.group(1) if g else 'Israel',logo=lg.group(1) if lg and lg.group(1) else None))
for d in ('catalog/tv','meta/tv','stream/tv'): os.makedirs(f'{out}/{d}',exist_ok=True)
gen=sorted({x['genre'] for x in items})
json.dump(dict(id='community.premiumtv.il',version='1.0.0',name='PremiumTV IL',description='Free Israeli live channels',resources=['catalog','meta','stream'],types=['tv'],idPrefixes=['pretv_'],behaviorHints=dict(configurable=False),catalogs=[dict(type='tv',id='premiumtv_il',name='PremiumTV IL',extra=[dict(name='genre',options=gen,isRequired=False)])]),open(f'{out}/manifest.json','w'),ensure_ascii=False)
metas=[]
for x in items:
    m=dict(id=x['id'],type='tv',name=x['name'],poster=x['logo'],posterShape='square',logo=x['logo'],genres=[x['genre']])
    metas.append(m)
    json.dump(dict(meta=dict(m,background=x['logo'],description=x['name']+' live')),open(f"{out}/meta/tv/{x['id']}.json",'w'),ensure_ascii=False)
    json.dump(dict(streams=[dict(url=x['url'],name='Live',title=x['name'])]),open(f"{out}/stream/tv/{x['id']}.json",'w'),ensure_ascii=False)
json.dump(dict(metas=metas),open(f'{out}/catalog/tv/premiumtv_il.json','w'),ensure_ascii=False)
for g in gen:
    os.makedirs(f'{out}/catalog/tv/premiumtv_il',exist_ok=True)
    json.dump(dict(metas=[m for m in metas if m['genres'][0]==g]),open(f'{out}/catalog/tv/premiumtv_il/genre={g}.json','w'),ensure_ascii=False)
