"""Offline controls, with no provider dispatch."""
import run
from run import P, r, m, json
from components import bundle
from collections import Counter
from verify import audit
rows,data=run.build()
assert r.dump(rows)==(P/'schedule.json').read_bytes()
assert r.dump(run.auto.profile())==(P/'profile.json').read_bytes()
_,v=m.inventory()
words={k:len(bundle(m,v,k).split()) for k in ['S1','O','K','T','S8']}
assert words['S8']==sum(words[x] for x in 'OKT')-2*words['S1']
assert len(set(row['bundle'] for row in rows))==5
assert len({row[role] for row in rows for role in ['rate','solve','compare'] if role in row})==60
assert set(Counter((row['arm'],row['case']) for row in rows).values())=={3}
for case in ('V3','V4'):
    assert len({data[x['key']][1] for x in rows if x['case']==case})==1
previous=json.loads((P.parent/'ablation01/schedule.json').read_bytes())
for row in rows:
    if row['arm'] in ('S1','S8'):
        assert all(row['request']==x['request'] for x in previous if x['case']==row['case'] and x['arm']==row['arm'])
print(words)
print('All 30 assignments, 10 request hashes, control equivalence and 60 unique roles verified.')
audit(P,rows,data)
