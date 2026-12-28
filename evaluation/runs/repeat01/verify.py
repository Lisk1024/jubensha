"""Offline verification and descriptive statistics for the six scheduled games."""
import json,statistics,subprocess,sys
from run import preflight,sequence,model
from review import P,r,packet,order,auto

def check():
    data,refs=preflight()
    assert json.loads((P/'profile.json').read_bytes())==auto.profile()
    log=json.loads((P/'delivery.json').read_bytes())
    subprocess.run([sys.executable,'-B',P/'routes.py'],check=True)
    for case in '34':
        scores,outputs,items=[],set(),{}
        critical=0
        for k in sorted(x for x in sequence if x.endswith(case)):
            folder=P/k
            rec=json.loads((folder/'record.json').read_bytes())
            game=(folder/'output.md').read_bytes()
            assert r.sha(game)==rec['output_sha256'] and len(game.decode().split())==rec['words']
            assert rec['model']==model and rec['finish_reason'] in ('stop','length')
            assert rec['request_sha256']==next(x['request_sha256'] for x in refs if x['trial']=='271'+case)
            if k in ("14","24"):
                failed=json.loads((folder/"failed.json").read_bytes())
                assert failed["http"]==503 and failed["request_sha256"]==rec["request_sha256"]
                assert failed["ended"]<rec["started"]
            grade=data['V'+case][1]+game
            assert r.sha(grade)==rec['evaluator_sha256']
            outputs.add(r.sha(game))
            for role,response in [('rate','rating.json'),('solve','finding.md'),('compare','comparison.md')]:
                if role!='rate' and case=='3':
                    continue
                req=json.loads((folder/(role+'.json')).read_bytes())
                assert auto.profile()['spawn'].items()<=req.items()
                token={'rate':'r8'+str(order.index(k)+1),'solve':'s8'+k[0],'compare':'c8'+k[0]}[role]
                assert req['task_name']==token
                payload=grade if role=='rate' else packet(k,role)
                assert r.sha(payload)==log[token]['packet']
                assert r.sha((folder/response).read_bytes())==log[token]['answer']
                if len(payload)>auto.PAGE_BYTES:
                    assert f'the {len(list(auto.pages(payload)))} numbered files' in req['message']
            file=next(folder/name for name in ('transcription.json','rating.json') if (folder/name).exists())
            result=json.loads(subprocess.check_output([sys.executable,'-B',r.EVAL/'check.py',file]))
            scores.append(result['mean'])
            rows=json.loads(file.read_bytes())
            flags=[x['id'] for x in rows if x['severity']=='critical']
            critical+=bool(flags)
            for row in rows:
                key=row['id']
                items[key]=items.get(key,0)+row['score']
            print(k,*result['mean_dimensions'].values(),scores[-1],rec['words'],rec['finish_reason'],
                  rec['usage'].get('prompt_tokens_details',{}).get('cached_tokens'),','.join(flags))
        print('V'+case,'mean %.2f SD %.2f range %d–%d critical %d/3 duplicates %d'%(
            statistics.mean(scores),statistics.stdev(scores),min(scores),max(scores),critical,3-len(outputs)))
        for n in range(1,7):
            print('B'+str(n),*[items[x] for x in sorted(items) if x.startswith('B'+str(n)+'.')])
    assert len(log)==12
if __name__=='__main__':
    check()
