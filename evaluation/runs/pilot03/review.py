"""Prepare a single anonymous dispatch or collect its response from local transport."""
import sys,json,re,shutil,subprocess,hashlib
from pathlib import Path
P=Path(__file__).resolve().parent
E=P.parents[1]
sys.path[:0]=[str(E),str(E/'portability')]
import replay as r, dispatch_auto as auto
order='3534 2713 3514 2733 2714 3533 2734 3513'.split()
def source(k):
    return r.LOCAL/'runs'/('pilot03-'+k[:2]+'-'+k[2])/('V'+k[3])
def archive():
    for k in order:
        src=source(k)
        dest=P/k
        dest.mkdir(exist_ok=True)
        rec=json.loads((src/'record.json').read_bytes())
        for item in ('request','response','output','evaluator'):
            data=(src/(item+('.json' if item in ('request','response') else '.md'))).read_bytes()
            assert r.sha(data)==rec[item+'_sha256']
        for name in ('output.md','record.json'):
            f=dest/name
            if f.exists(): assert f.read_bytes()==(src/name).read_bytes()
            else: shutil.copyfile(src/name,f)
        print(k,rec['words'],rec['finish_reason'],rec['usage']['completion_tokens'])
def packet(k,role):
    f=P/k
    if role=='rate': return (source(k)/'evaluator.md').read_bytes()
    assert k.endswith('4')
    parts=[r.role(b'Common instruction'),r.role(b'Blind Solver' if role=='solve' else b'Comparison reviewer'),(f/'packet.md').read_bytes()]
    if role=='compare':
        for name in ('finding.md','output.md'):
            parts.append((f/name).read_bytes())
    return b'\n\n'.join(parts)
if __name__=='__main__':
    if len(sys.argv)==1: archive(); sys.exit()
    role,k,*args=sys.argv[1:]
    f=P/k
    payload=packet(k,role)
    log=f/(role+'.json')
    if args:
        assert not log.exists()
        req=auto.prepare(auto.profile(),args[0],payload)
        log.write_bytes(r.dump(req))
    req=json.loads(log.read_bytes())
    folder=Path(re.search('/tmp/relay-[a-z0-9_]+',req['message'])[0])
    assert payload==(folder/'message.in').read_bytes()
    pages=sorted(folder.glob('page-*'))
    if pages: assert payload==b''.join(i.read_bytes() for i in pages)
    if args:
        print(k,args[0],folder,len(pages),len(payload))
    else:
        out=f/{'rate':'rating.json','solve':'finding.md','compare':'comparison.md'}[role]
        content=(folder/'answer.out').read_bytes()
        assert content and (not out.exists() or out.read_bytes()==content)
        out.write_bytes(content)
        if role=='rate':
            result=json.loads(subprocess.check_output([sys.executable,'-B',E/'check.py',out]))
            print(k,result['mean_dimensions'],result['mean'],sum(x['severity']=='critical' for x in json.loads(content)))
        else: print(k,role,r.sha(content))
