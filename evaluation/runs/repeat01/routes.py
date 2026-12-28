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
        if k=="24" and a in (74,76,78,80): excerpt=excerpt.split("Ask: ",1)[1]
        parts.append(f'[P{i}] '+excerpt)
        trace.append(f'- P{i} · output.md L{a}–{b}')
    packet='\n\n'.join(parts).encode()
    route='First seat. Passive, no optional disclosures or speculation, before first binding finding. Public A and own booklet only, then public prompts and released exhibits in play order.\n\n'+note+'\n\n'+'\n'.join(trace)+'\n\nSHA-256 '+hashlib.sha256(packet).hexdigest()+'\n'
    for name,data in [('packet.md',packet),('route.md',route.encode())]:
        file=f/name
        if file.exists(): assert file.read_bytes()==data
        else: file.write_bytes(data)
lock('34','1-12 59-59 111-120 63-63 65-65 202-206 69-69 71-71',
     'Elara. L76–81 gives C4 to her in R2 despite the R1 label at L54 and L203. Include the complete printed card. All other cards remain private. No scripted defence content. SAY-02 and 05 are unscheduled. Stop before collection, excluding SAY-08.')
lock('14','1-32 87-87 121-127 89-89 173-177 179-183 185-188 90-91',
     'Julian. L94–98 distributes C1–3 privately but L81–83 mandates sharing. Interpret as full group sharing before commitment, although no audience or enforcement is specified. This is a qualified route. C4 hidden without pressure. SAY-2 unscheduled.')
lock('24','1-23 94-94 105-112 74-74 95-95 163-169 76-76 96-96 171-178 78-78 97-97 195-199 80-80 98-98 201-206',
     'Bun. L73–83 and D. Include only the quoted questions in the discussion steps. C1/5 public and C2/6 shared with Bean. C3/4 go to other roles. No specific peer statement mandated. End before the secret vote.')
