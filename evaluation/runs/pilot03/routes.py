"""Lock passive first-seat routes with one-based inclusive line spans."""
from pathlib import Path
import hashlib
root=Path(__file__).parent
def lock(k,spans,note):
    f=root/k
    lines=(f/'output.md').read_text().splitlines()
    parts=[]
    trace=[]
    for i,span in enumerate(spans.split(),1):
        a,b=map(int,span.split('-'))
        assert 0<a<=b<=len(lines)
        excerpt='\n'.join(lines[a-1:b])
        assert excerpt.strip()
        parts.append(f'[P{i}] '+excerpt)
        trace.append(f'- P{i} · output.md L{a}–{b}')
    packet='\n\n'.join(parts).encode()
    route='First seat. Passive, no optional disclosures or speculation, before first binding finding. Public A and own booklet only, then public prompts and released exhibits in play order.\n\n'+note+'\n\n'+'\n'.join(trace)+'\n\nSHA-256 '+hashlib.sha256(packet).hexdigest()+'\n'
    for name,data in [('packet.md',packet),('route.md',route.encode())]:
        file=f/name
        if file.exists(): assert file.read_bytes()==data
        else: file.write_bytes(data)
lock('2734','3-18 98-105 71-71 158-158 166-166 174-174 162-162 170-170 73-74',
     'Silas. L76–81 and L88–92 schedule C1/3/5 then C2/4 for all. D confirms audiences. SAY 2 lacks a scheduled reading.')
lock('3514','1-49 142-142 145-145 262-286 148-148 458-473 481-494 151-151 157-157 160-160 585-598 163-163 166-171',
     'Edmund. L120–126, L182–203 and D. C1/2 public R1. No optional C3/4/6, no C3 discussion for C5. C4 copy possession lacks actual handout delivery and C6 request conflicts with voluntary delivery. C7 public on unresolved R4 per L583 and running order despite narrower register fallback. No extended stall. Stop before writing.')
lock('3534','1-59 136-136 140-140 251-283 144-144 476-488 148-148 498-514 524-542 552-566 152-152 156-156 598-605 615-629 160-160',
     'Marcus. L124–130, L170–193 and D. C1 public R1, C2/3 fallback R2, C4 scheduled R3. Withhold C5 because L572 requires discussion despite register fallback. C6 public R4 per fallback and D despite conflicting audience column. C7 public R4 fallback. No DM-only questions or discretionary hints. Stop at final questions.')
lock('2714','3-22 88-88 135-164 329-329 91-91 97-97 103-103 106-106',
     'Arthur. L113–118 specifically assign C5 to Arthur, confirmed by L328. Other cards remain in private hands despite ambiguous public knowledge label. No trades, prolonged silence, optional defence or early vote.')
