"""Offline verification of Pilot05. Run with python3 -B."""
from review import P,E,order,packet,auto,r,target
import json,run,check,re
from pathlib import Path

def load(p):
    return json.loads(p.read_bytes())

def verify():
    for line in (P/'F0.sha256').read_text().splitlines():
        digest,name=line.split('  ')
        assert r.sha((E.parent/name).read_bytes())==digest
    assert run.manifest(run.packets())==(P/'requests.json').read_bytes()
    roles=set()
    totals=[0,0]
    profile=auto.profile()['spawn']
    for item in load(P/'requests.json'):
        k=item['trial']
        d=P/k
        meta=load(d/'record.json')
        assert meta['request_sha256']==item['request_sha256'] and meta['model']==item['model']
        game=(d/'output.md').read_bytes()
        assert r.sha(game)==meta['output_sha256'] and r.sha(packet(k,'rate'))==meta['evaluator_sha256']
        assert meta['http']==200 and len(game.decode().split())==meta['words']
        for i,name in enumerate(['prompt_tokens','completion_tokens']):
            totals[i]+=meta['usage'][name]
        for role in (target if k.endswith('4') else ['rate']):
            cfg=load(d/(role+'.json'))
            lock=load(d/(role+'-lock.json'))
            assert all(cfg[key]==value for key,value in profile.items())
            assert cfg['task_name']==lock['child'] and lock['child'] not in roles
            roles.add(lock['child'])
            assert r.sha(packet(k,role))==lock['packet_sha256']
            assert r.sha((d/target[role]).read_bytes())==lock['sha256']
        rating=d/'rating.json'
        if k=='2714':
            rating=d/'transcription.json'
            assert rating.read_bytes()==(d/'rating.json').read_bytes().replace(bytes([92,39]),bytes([39]))
        scores=check.read_rating(rating)
        dims=[sum(v for i,v in scores.items() if i.startswith('B'+str(j)+'.')) for j in range(1,7)]
        critical=sum(a['severity']=='critical' for a in load(rating))
        print(k,meta['finish_reason'],meta['words'],dims,sum(dims),critical)
    assert len(roles)==16
    print('Roles',len(roles),'Usage',totals)

if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions required')
    verify()
