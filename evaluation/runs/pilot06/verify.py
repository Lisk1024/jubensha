# Offline review check, run after extracting the complete ZIP
from pathlib import Path
import hashlib,json
d=Path(__file__).resolve().parent
for q in json.loads((d/'requests.json').read_bytes()):
    p=d/q['trial']
    a=json.loads((p/'audit.json').read_bytes())
    assert a['request_sha256']==q['request_sha256']
    assert hashlib.sha256((p/'output.md').read_bytes()).hexdigest()==a['output_sha256']
    r=json.loads((p/'rating.json').read_bytes())
    assert [v['id'] for v in r]==[f'B{i}.{j+1}' for i,n in enumerate((5,5,7,5,5,3),1) for j in range(n)]
    print(p.name,[sum(v['score'] for v in r if v['id'].startswith(f'B{i}.')) for i in range(1,7)],sum(v['score'] for v in r))
