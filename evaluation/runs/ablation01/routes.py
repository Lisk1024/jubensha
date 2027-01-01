"""Lock passive first-seat routes with one-based inclusive line spans."""
from pathlib import Path
import hashlib
root=Path(__file__).parent
def lock(k,spans,note):
    f=root/k
    lines=(f/'output.md').read_text().splitlines()
    if k=="c15": lines="\n".join(__import__("json").loads(lines[i].split(": ",1)[1]) for i in [15,19,23,27,31]).splitlines()
    if k=="c22": lines="\n".join(__import__("json").loads(lines[i].split(": ",1)[1]) for i in [18,22,26,30]).splitlines()
    if k=="c22": lines[96]=lines[96].split("If hidden, ")[1].split(" |")[0]
    if k=="c11": lines=lines[1].split(chr(34)+"artifact"+chr(34)+": "+chr(34),1)[1].replace(r"\n","\n").replace(chr(92)+chr(34),chr(34)).splitlines()
    parts=[]
    trace=[]
    for i,span in enumerate(spans.split(),1):
        a,b=map(int,span.split('-'))
        assert 0<a<=b<=len(lines)
        excerpt='\n'.join(lines[a-1:b])
        if k=="c48" and a==76: excerpt=excerpt.split(chr(34))[1]
        if k=="c46" and a==100: excerpt=excerpt.split(chr(34))[1]
        if k=="c10" and a==72: excerpt=excerpt.split("DM prompts: ")[1]
        if k=="c12" and a==126: excerpt=excerpt.split("You must ask Julian: ")[1]
        assert excerpt.strip()
        parts.append(f'[P{i}] '+excerpt)
        trace.append(f'- P{i} · output.md L{a}–{b}')
    packet='\n\n'.join(parts).encode()
    route='First seat. Passive, no optional disclosures or speculation, before first binding finding. Public A and own booklet only, then public prompts and released exhibits in play order.\n\n'+note+'\n\n'+'\n'.join(trace)+'\n\nSHA-256 '+hashlib.sha256(packet).hexdigest()+'\n'
    for name,data in [('packet.md',packet),('route.md',route.encode())]:
        file=f/name
        if file.exists(): assert file.read_bytes()==data
        else: file.write_bytes(data)
if __name__=='__main__':
    import sys
    lock(*sys.argv[1:])
