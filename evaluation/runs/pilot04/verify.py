"""Verify shared records offline. No provider credentials required."""
from review import P,E,order,packet,auto,r,target
from pathlib import Path
import json,subprocess,sys,hashlib
import run

def load(p):
    return json.loads(p.read_bytes())

def verify():
    for line in (P/'F0.sha256').read_text().splitlines():
        digest,name=line.split('  ')
        assert r.sha((E.parent/name).read_bytes())==digest
    frozen=run.manifest(run.packets())
    assert frozen==(P/'requests.json').read_bytes()
    profile=auto.profile()['spawn']
    roles=set()
    usage=[0,0]
    results={}
    for item in json.loads(frozen):
        k=item['trial']
        d=P/k
        meta=load(d/'record.json')
        assert meta['request_sha256']==item['request_sha256']
        assert meta['model']==item['model'] and meta['http']==200
        game=(d/'output.md').read_bytes()
        assert r.sha(game)==meta['output_sha256'] and len(game.decode().split())==meta['words']
        assert r.sha(packet(k,'rate'))==meta['evaluator_sha256']
        for i,col in enumerate(['prompt_tokens','completion_tokens']):usage[i]+=meta['usage'][col]
        for role in (['rate','solve','compare'] if k[-1]=='4' else ['rate']):
            req=load(d/(role+'.json'))
            lock=load(d/(role+'-lock.json'))
            token=req['task_name']
            assert token not in roles and profile.items()<=req.items()
            assert lock['child']=='/root/'+token
            roles.add(token)
            data=packet(k,role)
            assert lock['packet']==r.sha(data)
            assert f"through {len(list(auto.pages(data))):02}" in req['message']
            assert lock['sha256']==r.sha((d/target[role]).read_bytes())
        file=d/'rating.json'
        if (d/'transcription.json').exists():file=d/'transcription.json'
        s=json.loads(subprocess.check_output([sys.executable,'-B',E/'check.py',file]))
        dims=list(s['mean_dimensions'].values())
        critical=[v['id'] for v in load(file) if v['severity']=='critical']
        results[k]=dims+[s['mean'],len(critical)]
        print(k,meta['words'],*results[k],critical)
    assert len(roles)==16
    for m in ('27','35'):
        for a in ('1','4'):
            pairs=[results[m+a+c] for c in ('3','4')]
            print(m,a,[sum(v)/2 for v in zip(*pairs)])
    print('Verified role records',len(roles),'Qwen usage',usage)
if __name__=='__main__':verify()
