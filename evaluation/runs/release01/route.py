from pathlib import Path
P=Path(__file__).resolve().parent
source=(P/'b18/output.md').read_text().splitlines()
spans='1-26 100-100 146-156 202-209 211-216 218-223 225-233 104-104 235-240 242-247 249-254 108-108 256-261 263-270 272-279 116-116 120-120'
parts=[]
for i,s in enumerate(spans.split(),1):
    a,b=map(int,s.split('-'))
    parts.append(f'[P{i}] '+'\n'.join(source[a-1:b]))
data='\n\n'.join(parts).encode()
out=P/'packet.md'
if out.exists(): assert data==out.read_bytes()
else: out.write_bytes(data)
