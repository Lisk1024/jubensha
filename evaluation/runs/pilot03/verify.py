"""Verify archive offline without local provider files or child scratch space."""
from review import P,r,order,auto,packet
import json,subprocess,sys,hashlib
def check():
    for line in (P/'F0.txt').read_text().splitlines()[1:10]:
        digest,name=line.split('  ')
        assert r.sha((P.parents[2]/name).read_bytes())==digest
    settings=auto.profile()
    seen=set()
    for k in order:
        f=P/k
        record=json.loads((f/'record.json').read_bytes())
        game=(f/'output.md').read_bytes()
        model,limit=('qwen3.6-27b',8192) if k.startswith('27') else ('qwen4-35b-a3b',24576)
        prompt,grade=r.packets()['V'+k[3]]
        if k[2]=='3':
            prompt=prompt.replace((P.parent/'iteration-01/bundle.md').read_bytes(),(P.parent/'iteration-03/bundle.md').read_bytes())
        body=dict(model=model,max_tokens=limit,messages=[dict(role='user',content=prompt.decode())])
        if limit==24576: body['enable_thinking']=False
        assert record['request_sha256']==r.sha(r.dump(body))
        assert record['model']==model and record['output_sha256']==r.sha(game)
        assert record['evaluator_sha256']==r.sha(grade+game)
        assert len(game.decode().split())==record['words']
        for role in (['rate','solve','compare'] if k.endswith('4') else ['rate']):
            req=json.loads((f/(role+'.json')).read_bytes())
            assert settings['spawn'].items() <= req.items()
            assert req['task_name'] not in seen
            seen.add(req['task_name'])
            data=grade+game if role=='rate' else packet(k,role)
            if len(data)>auto.PAGE_BYTES:
                assert f'the {len(list(auto.pages(data)))} numbered files' in req['message']
        if k.endswith('4'):
            assert (f/'comparison.md').stat().st_size
            assert r.sha((f/'packet.md').read_bytes()) in (f/'route.md').read_text()
        file=next(x for x in [f/'clarified.json',f/'transcription.json',f/'rating.json'] if x.exists())
        subprocess.run([sys.executable,'-B',r.EVAL/'check.py',file],check=True,stdout=subprocess.DEVNULL)
    print('Verified 8 requests and games, 8 ratings, 4 blind pairs and',len(seen),'role records')
if __name__=='__main__': check()
