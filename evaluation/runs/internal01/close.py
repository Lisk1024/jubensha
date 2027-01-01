"""Derive the checks for an incomplete study. Never treat it as complete."""
from adapt import derive,p,skip
import json
missing=sorted(x.parent.name for x in p.glob('c*/failed-supplement.json'))
assert missing
for k in missing:
 f=p/k
 for name in ['failed.json','failed-supplement.json']:
  rec=json.loads((f/name).read_text())
  assert rec.get('http') in (None,503) and rec['ended'] and not (f/'output.md').exists()
derive()
def revise(name,fn):
 path=p/name
 path.write_text(fn(path.read_text()))
rev=lambda s:s.replace('not in '+repr(skip),'not in '+repr(skip+missing))
revise('role_live.py',rev)
revise('verify_live.py',rev)
print('Missing',missing)
