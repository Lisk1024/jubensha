"""Offline live state. Never treats a folder alone as success."""
from run import check,source,P,json
from collections import Counter
rows,_=check()
stats=Counter()
for row in rows:
    k=row['key']
    log=source(row)/'record.json'
    f=P/k
    if not log.exists():continue
    rec=json.loads(log.read_bytes())
    key='pending' if 'ended' not in rec else rec.get('http','error')
    stats[key]+=1
    if key!=200: print(k,row['arm'],key,rec['started'])
print(dict(stats))
for fn in ['output.md','rating.json','finding.md','comparison.md']:
    print(fn,len(list(P.glob('c??/'+fn))))
