from pathlib import Path
import json
for k in ['c14','c15']:
 f=Path(__file__).parent/k
 s=(f/'output.md').read_text()
 obj=json.loads(s)
 content=obj['response'] if k=='c14' else obj['artifacts'][0]['content']
 (f/'decoded.md').write_text(content)
