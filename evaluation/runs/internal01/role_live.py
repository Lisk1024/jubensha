"""Prepare or collect a frozen anonymous role. This helper makes no calls."""
from run import P,E,r,auto,check,sys,json,subprocess
import re
from pathlib import Path
answers={'rate':'rating.json','solve':'finding.md','compare':'comparison.md'}
def lock(f,filename,names):
    data=''.join(r.sha((f/name).read_bytes())+'  '+name+'\n' for name in names)
    path=f/filename
    if path.exists():assert path.read_text()==data
    else:
        with path.open('x') as output:output.write(data)
def handle(row,data,role,prepare):
    k=row['key']
    f=P/k
    assert k not in ['c19', 'c04', 'c12', 'c18', 'c26']
    token=row[role]
    game=(f/'output.md').read_bytes()
    rec=json.loads((f/'record.json').read_bytes())
    assert r.sha(game)==rec['output_sha256'] and rec['request_sha256']==row['request']
    if role=='rate':
        payload=data[k][1]+game
        assert r.sha(payload)==rec['evaluator_sha256']
    else:
        lock(f,'route.sha256',['output.md','route.md','packet.md'])
        parts=[r.role(b'Common instruction'),r.role(b'Blind Solver' if role=='solve' else b'Comparison reviewer'),(f/'packet.md').read_bytes()]
        if role=='compare':
            lock(f,'finding.sha256',['route.sha256','finding.md'])
            parts.extend([(f/'finding.md').read_bytes(),game])
        payload=b'\n\n'.join(parts)
    log=f/(role+'.json')
    if prepare:
        assert not log.exists()
        if role=='rate':
            assert all((P/x['key']/'rate.json').exists() for x in rows if x['rank']<row['rank'] and x['key'] not in ['c19', 'c04', 'c12', 'c18', 'c26'])
        req=auto.prepare(auto.profile(),token,payload)
        with log.open('xb') as out:out.write(r.dump(req))
    req=json.loads(log.read_bytes())
    assert req['task_name']==token
    folder=Path(re.search('/tmp/relay-[a-z0-9_]+',req['message'])[0])
    assert payload==(folder/'message.in').read_bytes()
    pages=sorted(folder.glob('page-*'))
    if pages:assert payload==b''.join(x.read_bytes() for x in pages)
    if prepare:
        print(json.dumps(req))
        return
    answer=(folder/'answer.out').read_bytes()
    assert answer.strip()
    path=f/answers[role]
    if path.exists(): assert path.read_bytes()==answer
    else:
        with path.open('xb') as out:out.write(answer)
    print(k,role,token,len(answer),r.sha(answer))
    if role=='rate':
        score=json.loads(subprocess.check_output([sys.executable,'-B',E/'check.py',path]))
        print(score['mean_dimensions'],score['mean'])
if __name__=='__main__':
    rows,data=check()
    action,role,*keys=sys.argv[1:]
    assert action in ('prepare','collect') and role in answers and keys
    for k in keys:
        handle(next(x for x in rows if x['key']==k),data,role,action=='prepare')
