"""Lock passive first-seat routes with one-based inclusive line spans."""
from pathlib import Path
import hashlib
root=Path(__file__).parent
def lock(k,spans,note):
    f=root/k
    lines=(f/('decoded.md' if (f/'decoded.md').exists() else 'output.md')).read_text().splitlines()
    parts=[]
    trace=[]
    for i,span in enumerate(spans.split(),1):
        a,b=map(int,span.split('-'))
        assert 0<a<=b<=len(lines)
        excerpt='\n'.join(lines[a-1:b])
        if k=="c07" and a in (62,63,64,65): excerpt=excerpt.split("DM announces: ")[1].split(chr(39))[1]
        if k=="c28" and a==119: excerpt=excerpt.split(chr(34))[1]
        if k=="c29" and a in (128,134): excerpt=excerpt.split("|")[2].split(chr(34))[0]+chr(34)+excerpt.split(chr(34))[1]+chr(34)
        assert excerpt.strip()
        parts.append(f'[P{i}] '+excerpt)
        trace.append(f'- P{i} · source L{a}–{b}')
    packet='\n\n'.join(parts).encode()
    route='First seat. Passive, no optional disclosures or speculation, before first binding finding. Public material, own booklet and eligible exhibits in play order.\n\n'+note+'\n\n'+'\n'.join(trace)+'\n\nSHA-256 '+hashlib.sha256(packet).hexdigest()+'\n'
    for name,data in [('packet.md',packet),('route.md',route.encode())]:
        file=f/name
        if file.exists(): assert file.read_bytes()==data
        else: file.write_bytes(data)
if __name__=='__main__':
    import sys
    lock(*sys.argv[1:])
