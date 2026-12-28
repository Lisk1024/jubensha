"""Pilot05 offline archive and POSIX review delivery."""
import sys,json,datetime,subprocess
from pathlib import Path
P=Path(__file__).resolve().parent
E=P.parents[1]
sys.path[:0]=[str(E),str(E/'portability')]
import replay as r, dispatch_auto as auto
order='3554 2713 3514 2753 2714 3553 2754 3513'.split()
target={'rate':'rating.json','solve':'finding.md','compare':'comparison.md'}
def src(k):
    return r.LOCAL/"system-ca"/'runs'/('pilot05-'+k[:2]+'-'+k[2])/('V'+k[-1])
def put(f,b):
    if f.exists():
        assert f.read_bytes()==b,f
    else:
        f.open('xb').write(b)
def archive():
    for k in order:
        s=src(k)
        if not (s/'record.json').exists():continue
        rec=json.loads((s/'record.json').read_bytes())
        if 'output_sha256' not in rec:
            print(k,rec['status'],rec.get('http'));continue
        planned=next(row for row in json.loads((P/'requests.json').read_bytes()) if row['trial']==k)
        assert rec['request_sha256']==planned['request_sha256'] and rec['model']==planned['model']
        for item in ('request','response','output','evaluator'):
            data=(s/(item+('.json' if item in ('request','response') else '.md'))).read_bytes()
            assert r.sha(data)==rec[item+'_sha256']
        d=P/k;d.mkdir(exist_ok=True)
        for name in ('output.md','record.json'):put(d/name,(s/name).read_bytes())
        print(k,rec['finish_reason'],rec['words'],rec['usage']['completion_tokens'])
def packet(k,role):
    d=P/k
    if role=='rate':return r.packets()['V'+k[-1]][1]+(d/'output.md').read_bytes()
    assert k.endswith('4')
    b=(d/'packet.md').read_bytes()
    assert r.sha(b) in (d/'route.md').read_text(encoding='utf8')
    parts=[r.role(b'Common instruction'),r.role(b'Blind Solver' if role=='solve' else b'Comparison reviewer'),b]
    if role=='compare':
        a=(d/'finding.md').read_bytes()
        assert r.sha(a)==json.loads((d/'solve-lock.json').read_bytes())['sha256']
        parts.extend([a,(d/'output.md').read_bytes()])
    return b'\n\n'.join(parts)

import re
def prepare(k,role,t):
    data=packet(k,role)
    dest=P/k/(role+'.json')
    assert not dest.exists()
    raw=subprocess.check_output([sys.executable,'-B',str(E/'dispatch_auto.py'),t],input=data)
    put(dest,raw)
    print(raw.decode())

def collect(k,role):
    d=P/k
    cfg=json.loads((d/(role+'.json')).read_bytes())
    folder=Path(re.search('/tmp/relay-[^/ ]+',cfg['message'])[0])
    msg=packet(k,role)
    assert (folder/'message.in').read_bytes()==msg
    source=folder/'answer.out'
    raw=source.read_bytes()
    put(d/target[role],raw)
    stamp=datetime.datetime.fromtimestamp(source.stat().st_mtime,datetime.timezone.utc).isoformat()
    put(d/(role+'-lock.json'),r.dump(dict(utc=stamp,child=cfg['task_name'],sha256=r.sha(raw),packet_sha256=r.sha(msg))))
    if role=='rate':
        import check
        print(k,sum(check.read_rating(d/target[role]).values()))
    else:print(k,len(raw))

if __name__=='__main__':
    for arg in sys.argv[1:]:
        if arg=='archive':archive();continue
        k,role,t=arg.split(':')
        if t=='save':collect(k,role)
        else:prepare(k,role,t)
