"""Internal01. No external generation without --send and a frozen approval."""
from pathlib import Path
import sys,os,random,json,subprocess
P=Path(__file__).resolve().parent
E=P.parents[1]
ROOT=E.parent
sys.path[:0]=[str(E),str(E/'portability')]
import module_audit as m, dispatch_auto as auto, replay as r
original=r.PINS
MODEL='qwen3.6-27b'
SEED=29821
def build():
    _,versions=m.inventory()
    packets=r.packets()
    base=(P.parent/'iteration-01/bundle.md').read_bytes()
    rng=random.Random(SEED)
    order=["S1","O","K","T","S8"]
    rng.shuffle(order)
    rows=[]
    data={}
    for b,case in enumerate(['V3','V4','V4','V3','V3','V4']):
        for arm in order[b%5:]+order[:b%5]:
            key=f'c{len(rows)+1:02}'
            from components import bundle as build_arm
            bundle=build_arm(m,versions,arm)
            old,grade=packets[case]
            assert old.count(base)==1
            prompt=old.replace(base,bundle)
            body=r.dump(dict(model=MODEL,max_tokens=8192,messages=[dict(role='user',content=prompt.decode())]))
            if arm=='S1':
                ref=json.loads((P.parent/'repeat01'/('1'+case[-1])/'record.json').read_bytes())
                assert ref['request_sha256']==r.sha(body)
            data[key]=(prompt,grade)
            rows.append(dict(key=key,block=b+1,draw=b//2+1,case=case,arm=arm,
                bundle=r.sha(bundle),prompt=r.sha(prompt),request=r.sha(body),input=r.sha((P.parent/'validation-02'/case/'input.md').read_bytes())))
    assert len({x['request'] for x in rows})==10 and len(rows)==30
    tokens=iter(rng.sample(['y'+str(i) for i in range(1000,9999)],60))
    for i,row in enumerate(rng.sample(rows,30),1):
        row.update(rank=i,rate=next(tokens))
    for row in rows:
        if row['case']=='V4':row.update(solve=next(tokens),compare=next(tokens))
    return rows,data

def source(row):
    return r.LOCAL/'runs'/('internal01-'+row['key'])/row['case']

def check():
    subprocess.run(['sha256sum','--quiet','-c',P/'F0.sha256'],cwd=ROOT,check=True)
    rows,data=build()
    assert r.dump(rows)==(P/'schedule.json').read_bytes()
    assert r.dump(auto.profile())==(P/'profile.json').read_bytes()
    return rows,data

def archive(row,data):
    k=row['key']
    src=source(row)
    f=P/k
    f.mkdir(exist_ok=True)
    log=(src/'record.json').read_bytes()
    rec=json.loads(log)
    assert rec['request_sha256']==row['request']==r.sha((src/'request.json').read_bytes())
    for name in ('record.json','output.md'):
        if (src/name).exists():
            buf=(src/name).read_bytes()
            if (f/name).exists():assert (f/name).read_bytes()==buf
            else:(f/name).write_bytes(buf)
    assert rec.get('model')==MODEL and rec.get('finish_reason') in ('stop','length'),(k,rec.get('http'),rec.get('status'))
    game=(src/'output.md').read_bytes()
    assert game.strip() and r.sha(game)==rec['output_sha256']
    assert r.sha((src/'response.json').read_bytes())==rec['response_sha256']
    assert r.sha(data[k][1]+game)==rec['evaluator_sha256']==r.sha((src/'evaluator.md').read_bytes())
    return rec

if __name__=='__main__':
    if sys.argv[1:]==['--prepare']:
        for name,obj in [('schedule.json',build()[0]),('profile.json',auto.profile())]:
            with (P/name).open('xb') as out:out.write(r.dump(obj))
        sys.exit()
    rows,data=check()
    print('Verified 30 cells, 10 requests and 60 role assignments')
