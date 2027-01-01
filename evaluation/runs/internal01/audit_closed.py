"""Validate all available evidence without asserting a complete design."""
import verify_live as v
from collections import Counter
from run import P,r
from analyse import read
import subprocess
rows,data=v.preflight()
subprocess.run(['sha256sum','--quiet','-c',P/'supplement.sha256'],cwd=v.ROOT,check=True)
v.audit(P,rows,data)
scores=read(P,['c19'])
assert {x['key'] for x in scores if x['status']=='missing'}=={'c04','c12','c18','c26'}
assert Counter(x['status'] for x in scores)=={'missing':4,'graded':25,'no game':1}
log=v.load(P/'delivery.json')
expected=set()
for x in rows:
 f=P/x['key']
 if (f/'failed.json').exists():
  assert (f/'failed.json').read_bytes()==(v.run.source(x)/'record.json').read_bytes() if v.run.source(x).exists() else True
  for name in ['failed.json','failed-supplement.json']:
   if (f/name).exists():
    record=v.load(f/name)
    assert record['request_sha256']==x['request'] and record.get('http') in (503,None)
 if not (f/'output.md').exists():
  assert (f/'failed-supplement.json').exists()
 elif x['key']!='c19':
  expected.update(x[role] for role in v.ANSWERS if role in x)
assert expected==set(log) and len(log)==51
assert Counter(x['role'] for x in log.values())=={'rate':25,'solve':13,'compare':13}
assert sum((P/x['key']/'failed.json').exists() for x in rows)==5
print('Closed with four missing. Verified 25 grades, 13 solves, 13 comparisons and one no-game.')
