"""One-time record of local transport receipts. Run only on the dispatch host."""
from relay import *
from datetime import datetime,timezone
import csv
def sha(x):return hashlib.sha256(x).hexdigest()
def stamp(x):return datetime.fromtimestamp(x.stat().st_mtime,timezone.utc).isoformat()
log={}
for k in 'g26 a94 w36 n38 f87 e61 x67 z93 j16 k82 l54 h87 r26 q52 c69 v31'.split():
    f=P/k
    msg=json.loads(read(f/'launch.json'))
    folder=Path(re.search('/tmp/relay-[a-z0-9_]+',msg['message'])[0])
    answer=folder/'answer.out'
    assert read(answer)==read(f/name(k))
    log[k]=dict(prepared=stamp(f/'launch.json'),delivery=stamp(answer),raw=k+'/'+name(k),packet_sha256=sha(read(f/'message.in')),answer_sha256=sha(read(answer)),**{x:msg[x] for x in ['model','fork_turns','reasoning_effort']})
with (P/'delivery.json').open('x') as f: f.write(json.dumps(log,indent=2)+'\n')
with (P/'runs.csv').open('x',newline='') as stream:
    w=csv.writer(stream,lineterminator='\n')
    w.writerow(next(x for x in (E/'records.md').read_text().splitlines() if x.startswith('trial,')).split(','))
    for k,case,split in [('g26','T2','development'),('a94','T3','development'),('w36','H1','seen'),('x67','P4','submission'),('l54','H2','held-out')]:
        data=read(P/k/'input.md')
        w.writerow([k,case,split,'S8','R1-Astra-auto',sha(payload(k)[:-len(data)-2]),sha(data),log[k]['answer_sha256'],log[k]['model'],'low','2500-3500 words soft',log[k]['delivery'],'complete','','One attempt'])
