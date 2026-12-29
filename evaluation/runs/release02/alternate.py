"""Prepare one pinned request or collect its verbatim answer. No inference."""
import sys,json,re,hashlib
from pathlib import Path
P=Path(__file__).resolve().parent
E=P.parents[1]
R=E.parent
S=R/'submission'
sys.path.insert(0,str(E))
import dispatch_auto as auto
def read(path): return path.read_bytes()
def role(title):
    return read(E/'roles.md').split(b'## '+title.encode()+b'\n\n')[1].split(b'\n##')[0].strip()
def payload(token):
    bundle=read(P.parent/'iteration-08/bundle.md')
    paths={'x67':['Generator wrapper',bundle,P/'x67/input.md'],
           'z93':['Independent operator for P6',P/'Q7.md',bundle],
           'k82':['Test Designer',P/'inland.md'],
           'l54':['Generator wrapper',bundle,P/'l54/input.md'],
           'q52':['Blind Solver',P/'packet.md'],
           'c69':['Comparison reviewer',P/'packet.md',P/'q52/answer.md',P/'l54/output.md'],
           'v31':['Originality reviewer',S/'final/input.md',S/'final/output.md',P/'l54/input.md',P/'l54/output.md']}
    for k in ['h87','r26']:
        paths[k]=['Evaluator',E/'rubric.md',P/'l54/input.md',P/'l54/output.md']
    for k,grader in [('w36','n38'),('g26','f87'),('a94','e61')]:
        paths[k]=['Generator wrapper',bundle,P/k/'input.md']
        paths[grader]=['Evaluator',E/'rubric.md',P/k/'input.md',P/k/'output.md']
    title,*args=paths[token]
    return b'\n\n'.join([role('Common instruction'),role(title)]+[read(x) if isinstance(x,Path) else x for x in args])
def name(k):
    return 'output.md' if k in ('x67','l54','g26','a94','w36') else 'rating.json' if k in ('h87','r26','n38','f87','e61') else 'answer.md'
if __name__=='__main__':
    k=sys.argv[1]
    f=P/k
    f.mkdir(exist_ok=True)
    data=payload(k)
    req=f/'launch.json'
    if not req.exists():
        msg=auto.prepare(auto.profile(),k,data)
        with (f/'message.in').open('xb') as out: out.write(data)
        req.write_text(json.dumps(msg,indent=2)+'\n')
        print(req.read_text())
    else:
        msg=json.loads(read(req))
        base=Path(re.search('/tmp/relay-[a-z0-9_]+',msg['message'])[0])
        assert read(f/'message.in')==data==read(base/'message.in')
        pages=sorted(base.glob('page-*'))
        if pages: assert b''.join(map(read,pages))==data
        raw=read(base/'answer.out')
        assert raw.strip()
        with (f/name(k)).open('xb') as out:out.write(raw)
        print(k,len(raw.decode().split()),hashlib.sha256(raw).hexdigest())
