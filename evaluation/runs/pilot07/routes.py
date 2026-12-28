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
        if k=="3514" and a==127: excerpt=excerpt.replace("[state round's evidence]", "the evidence")
        if excerpt.startswith("**SAY-"): excerpt=excerpt.split(":** ",1)[1]
        if a==b and "**SAY " in excerpt and "): " in excerpt: excerpt=excerpt.split("): ",1)[1]
        parts.append(f'[P{i}] '+excerpt)
        trace.append(f'- P{i} · output.md L{a}–{b}')
    packet='\n\n'.join(parts).encode()
    route='First seat. Passive, no optional disclosures or speculation, before first binding finding. Public A and own booklet only, then public prompts and released exhibits in play order.\n\n'+note+'\n\n'+'\n'.join(trace)+'\n\nSHA-256 '+hashlib.sha256(packet).hexdigest()+'\n'
    for name,data in [('packet.md',packet),('route.md',route.encode())]:
        file=f/name
        if file.exists(): assert file.read_bytes()==data
        else: file.write_bytes(data)
lock('2774','1-18 64-64 20-21 106-111 152-155 66-66 157-168 68-68 170-178 70-70',
     'Elara. L76–82 and card audiences mandate C1 then C2/3 then C4/5. Omit SAY labels and timing directions. Retain explicit answer and unknown facts printed in her own booklet L109–111. This leaks the finding and mechanism, so the seat cannot demonstrate independent deduction.')
lock('2714','1-20 60-60 102-108 62-62 157-160 177-180 61-61 63-63',
     'Arthur. L52–57 and L66–74. SAY-3 has no part boundaries, so include once at first use. Only C2 and C6 reach all. C5 timing differs but is private either way. Retain the interpretive note printed on C6 as potential leakage. Arthur already knows the incident. Only an award ballot is scheduled.')
lock('3574','1-36 220-253 509-509 519-527 115-115 119-119 123-123 442-442 452-469 473-473 483-505 127-127 131-131 135-135 139-139 143-143',
     'Margaret. L151–157 mandates C3 at setup and C1/2 R1 despite R2 in register and D. Both timings precede the award ballot. No triggers or requests for C4–6. Include printed visual descriptions. SAY 6 allows lying and is not binding. Do not expose private key questions. The actor knows her actions, so this is a qualified test.')
lock('3514','1-38 118-118 208-230 374-374 380-390 121-121 124-124 394-394 400-414 127-127 130-130 418-418 424-433 437-437 443-455 459-459 465-478 482-482 488-501 127-127 130-130 505-505 511-521 133-133 106-106 109-109 112-112',
     'Margaret. L145–150 and D. C1/2/5/7 automatic. C3 fallback. Interpret C4 backup release L439 as the full card, a generous reading since it may mean gossip alone. C6 private access per L224 and L484, no public sharing assumed. SAY-4 placeholder rendered as “the evidence”. L102–112 explicitly directs use of question stems with SAY-6. Exclude keys and later award vote.')
