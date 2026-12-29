from pathlib import Path
P=Path(__file__).resolve().parent
source=(P/'l54/output.md').read_text().splitlines()
spans='143-155 1-26 88-88 201-205 209-215 219-227 231-239 94-94 243-247 251-257 261-269 100-100 273-281 285-295 299-305 106-106 116-116 120-120'
parts=[]
for i,s in enumerate(spans.split(),1):
    a,b=map(int,s.split('-'))
    parts.append(f'[P{i}] '+'\n'.join(source[a-1:b]))
data='\n\n'.join(parts).encode()
out=P/'packet.md'
if out.exists(): assert data==out.read_bytes()
else: out.write_bytes(data)
