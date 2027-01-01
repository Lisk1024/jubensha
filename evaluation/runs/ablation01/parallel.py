"""One generator operator per arm. Enforce the amended wave order."""
import sys,os,subprocess
from run import P,ROOT,r,check,MODEL,source,archive
waves=[['S1','D','S8'],['S8+D','S7','without-E'],['without-D','without-M']]
stop=P/'HOLD'
def go(arm,send):
    rows,data=check()
    subprocess.run(['sha256sum','--quiet','-c',P/'waves.sha256'],cwd=ROOT,check=True)
    wave=next(i for i,g in enumerate(waves) if arm in g)
    jobs=[x for x in rows if x['arm']==arm]
    assert len(jobs)==6 and (P/'PAUSE').exists()
    print(arm,[x['key'] for x in jobs],flush=True)
    if not send:return
    env=dict(os.environ,JUBENSHA_MODEL=MODEL,JUBENSHA_MAX_TOKENS='8192')
    url,_,_=r.config(env)
    assert url.hostname=='cn-beijing.maas.qianwenaiapi.com' and url.port in (None,443) and url.path=='/compatible-mode/v1'
    assert (P/'c01/record.json').exists()
    for prior in rows:
        if any(prior['arm'] in g for g in waves[:wave]):
            assert (P/prior['key']/'output.md').exists() or (P/prior['key']/'missing.md').exists()
    for row in jobs:
        k=row['key']
        if (P/k/'missing.md').exists():continue
        if not source(row).exists():
            if stop.exists():sys.exit('HOLD before '+k)
            assert not (P/k).exists()
            check()
            print(k,r.now(),'start',flush=True)
            orig=r.PINS
            try:
                r.PINS={row['case']:row['prompt']}
                r.send('ablation01-'+k,row['case'],{row['case']:data[k]},env)
            finally:r.PINS=orig
        rec=archive(row,data)
        print(k,rec['finish_reason'],rec['words'],flush=True)
if __name__=='__main__':
    try:go(sys.argv[1],sys.argv[2:]==['--send'])
    except Exception:
        if '--send' in sys.argv:stop.touch()
        raise
