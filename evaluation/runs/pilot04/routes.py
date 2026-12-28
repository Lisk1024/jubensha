from review import *
def lock(k,spans,note):
    d=P/k
    lines=(d/'output.md').read_text(encoding='utf8').splitlines()
    parts=[];trace=[]
    for n,span in enumerate(spans.split(),1):
        a,b=map(int,span.split('-'))
        assert 0<a<=b<=len(lines)
        text='\n'.join(lines[a-1:b])
        assert text.strip()
        parts.append(f'[P{n}] '+text)
        trace.append(f'- P{n} · output.md L{a}–{b}')
    data='\n\n'.join(parts).encode()
    route='Passive first seat, no optional disclosures or trades. Stop before commitment. '+note+'\n\n'+'\n'.join(trace)+'\n\nSHA-256 '+r.sha(data)+'\n'
    put(d/'packet.md',data);put(d/'route.md',route.encode())
    print(k,len(data),len(parts))
lock('3514','3-56 134-134 137-137 247-267 401-421 429-444 140-140 143-143 452-466 474-496 532-550 146-146 149-149 153-155',
     'Margery. L169–175. No extra held card in the booklet. C1/2 setup. C3/4 by minute 10 of R2 per D L450,472. C6 at start R3. No theft or fabrication discussion before release deadlines, so no C7 or C5. Required accusation names first available other player, Dominic, for an incomplete account without adding an invented utterance. Questions included before any replies.')
lock('3544','3-44 210-228 117-117 120-120 350-355 486-488 502-504 123-123 126-126 129-129 372-377 132-132 418-425 394-401 466-471 135-135 138-138',
     'Reginald. No initial card per L228. C1/7/8 public. R3 forced deadlines L153,369 supply C2. Apply explicit public deadlines in D for C4 by R4, C3 and C6 before voting. Only the printed edited C3 is available. C5 before resolution (L439) may be after voting. Withhold it. D interleaves reliability and deduction notes with handouts. Strip those notes and delivery metadata, preserve observations and visuals. Qualified route, excluded from clean comparisons because C5 timing and exact private-to-public delivery are unclear.')
lock('2744','1-12 15-15 97-98 57-57 59-59 129-129 137-137 61-61 125-125 63-63 121-121 133-133 65-65 141-141 67-67 69-69 71-71',
     'Elara. Holds C3 at setup per L51,98,128. SAY-01 prohibits opening until instructed, SAY-02 says check materials, and C3 is public at minute 20 regardless. Place its text at first check. No optional sharing. Allow full rounds with no early solution. C5 at 15, C2 at 25, C1 at 30, C4 at 35, C6 at 40 per register and D. C4 and C6 use automatic deadlines despite abbreviated running order. SAY-09 follows collection, withheld. Own booklet states the required answer in its win condition. Retain that leak and exclude from clean deduction claims.')
lock('2714','3-19 124-125 105-105 150-151 162-163 106-106 107-107 108-108',
     'Al. No initial card. JSON-formatted public game fields and his own booklet reproduced verbatim. L111 schedules C1 and C4. No trades or optional speech so C2, C3, C5, C6 and C7 remain private under L68–100. No ballot or outcome.')
