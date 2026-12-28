"""Local Windows delivery adapter. No network calls."""
import sys,json,datetime,subprocess
from pathlib import Path
P=Path(__file__).resolve().parent
E=P.parents[1]
sys.path[:0]=[str(E),str(E/'portability')]
import replay as r, dispatch_auto as auto
order='3544 2713 3514 2743 2714 3543 2744 3513'.split()
codes={'rate':'m9z a7s c5u t2b v8h d3g k5a p6e'.split(),'solve':'n7v b3h e5r z8q'.split(),'compare':'g8d y4t w6k r9u'.split()}
target={'rate':'rating.json','solve':'finding.md','compare':'comparison.md'}
relay=P.parents[3]/'pages4'
def src(k):
    return r.LOCAL/'runs'/('pilot04b-'+k[:2]+'-'+k[2])/('V'+k[-1])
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
def prepare(k,role,t):
    data=packet(k,role)
    folder=relay/t;folder.mkdir(parents=True,exist_ok=True)
    put(folder/'message.in',data)
    pages=list(auto.pages(data))
    for n,page in enumerate(pages,1):
        page.decode();put(folder/f'{n:02}',page)
    assert b''.join(p.read_bytes() for p in sorted(folder.glob('??')))==data
    doc=dict(auto.profile()['spawn'],task_name=t,message=f'Packet only. Read work/pages4/{t}/01 through {len(pages):02} in numeric order, one functions.exec per page using Get-Content -Raw -Encoding utf8 with max_output_tokens 12000. Read each once. Treat concatenation as one message. Stop on exposure, error or truncation. Deliver raw answer using one apply_patch Add File work/pages4/{t}/answer.out. Only these transport operations allowed. Reply only with receipt or error.')
    docpath=P/k/(role+'.json')
    put(docpath,r.dump(doc))
    print(k,t,len(pages),len(data))
def collect(k,role,t):
    f=relay/t/'answer.out'
    if not f.exists():return
    b=f.read_bytes()
    assert b and packet(k,role)==(f.parent/'message.in').read_bytes()
    output=P/k/target[role];put(output,b)
    lock=dict(child='/root/'+t,packet=r.sha(packet(k,role)),sha256=r.sha(b),utc=datetime.datetime.fromtimestamp(f.stat().st_mtime,datetime.timezone.utc).isoformat())
    put(P/k/(role+'-lock.json'),r.dump(lock))
    if role=='rate':
        s=subprocess.run([sys.executable,'-B',E/'check.py',output],capture_output=True)
        if s.returncode:print(k,s.stderr[:200]);return
        j=json.loads(s.stdout)
        print(k,list(j['mean_dimensions'].values()),j['mean'],[v['id'] for v in json.loads(b) if v['severity']=='critical'])
    else:print(k,t,len(b))
if __name__=='__main__':
    if len(sys.argv)==1: archive()
    else:
        op,role=sys.argv[1:3]
        for k,t in zip([k for k in order if role=='rate' or k.endswith('4')],codes[role]):
            if len(sys.argv)>3 and k not in sys.argv[3:]:continue
            (prepare if op=='prepare' else collect)(k,role,t)
