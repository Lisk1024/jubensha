"""Verify archive offline without local provider files or child scratch space."""
from review import P,r,order,auto,packet
import json,subprocess,sys,run
def check():
    for line in (P/'F0.sha256').read_text().splitlines():
        digest,name=line.split('  ')
        assert r.sha((P.parents[2]/name).read_bytes())==digest
    packs=run.packets()
    assert run.manifest(packs)==(P/'requests.json').read_bytes()
    subprocess.run([sys.executable,'-B',P/'routes.py'],check=True)
    settings=auto.profile()
    hashes=json.loads((P/'packets.json').read_bytes())
    seen=set()
    for k in order:
        f=P/k
        record=json.loads((f/'record.json').read_bytes())
        game=(f/'output.md').read_bytes()
        model,_=run.MODELS[k[:2]]
        case='V'+k[3]
        grade=packs[k[2]][case][1]
        assert record['request_sha256']==r.sha(run.prepare(k[:2],case,k[2],packs))
        assert record['finish_reason'] in ('length','stop')
        assert record['model']==model and record['output_sha256']==r.sha(game)
        assert record['evaluator_sha256']==r.sha(grade+game)
        assert len(game.decode().split())==record['words']
        for role in (['rate','solve','compare'] if k.endswith('4') else ['rate']):
            req=json.loads((f/(role+'.json')).read_bytes())
            assert settings['spawn'].items() <= req.items()
            assert req['task_name'] not in seen
            seen.add(req['task_name'])
            data=grade+game if role=='rate' else packet(k,role)
            assert r.sha(data)==hashes[k+' '+role]
            if len(data)>auto.PAGE_BYTES:
                assert f'the {len(list(auto.pages(data)))} numbered files' in req['message']
        if k.endswith('4'):
            assert (f/'comparison.md').stat().st_size
            assert r.sha((f/'packet.md').read_bytes()) in (f/'route.md').read_text()
        file=next(x for x in [f/'clarified.json',f/'transcription.json',f/'rating.json'] if x.exists())
        subprocess.run([sys.executable,'-B',r.EVAL/'check.py',file],check=True,stdout=subprocess.DEVNULL)
    print('Verified 8 requests and games, 8 ratings, 4 blind pairs and',len(seen),'role records')
if __name__=='__main__': check()
