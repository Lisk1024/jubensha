"""One late supplement for each original 503 or recorded header read timeout without a game, after all primary attempts."""
import run, json, sys, os, subprocess
from run import P, ROOT, r, MODEL
def eligible(row):
    k=row['key']
    src=run.source(row)
    raw=(src/'record.json').read_bytes()
    record=json.loads(raw)
    assert record['ended'] and record['request_sha256']==row['request']==r.sha((src/'request.json').read_bytes())
    timeout='http' not in record and 'Read timeout before HTTP headers' in next((x.read_text() for x in (P/k/'missing.md',P/k/'primary-missing.md') if x.exists()),'')
    if record.get('http')!=503 and not timeout:
        assert (P/k/'output.md').exists() and record['http']==200
        return False
    assert (P/k/'failed.json').read_bytes()==raw
    assert not any((src/name).exists() for name in ('response.json','output.md','evaluator.md'))
    return True

def recover(row,data,send):
    k=row['key']
    folder=P/k
    case=row['case']
    name='ablation01-recovery-'+k
    path=r.LOCAL/'runs'/name/case
    if not path.exists():
        if not send:return
        assert not (P/'HOLD').exists()
        env=dict(os.environ,JUBENSHA_MODEL=MODEL,JUBENSHA_MAX_TOKENS='8192')
        url,_,_=r.config(env)
        assert url.hostname=='cn-beijing.maas.qianwenaiapi.com' and url.port in (None,443) and url.path=='/compatible-mode/v1'
        orig=r.PINS
        r.PINS={case:row['prompt']}
        try:r.send(name,case,{case:data[k]},env)
        finally:r.PINS=orig
    raw=(path/'record.json').read_bytes()
    record=json.loads(raw)
    assert record['ended'] and record['request_sha256']==r.sha((path/'request.json').read_bytes())==row['request']
    if record.get('http')!=200:
        (folder/'failed-supplement.json').write_bytes(raw)
        print(k,'supplement missing',record.get('http'))
        return
    if (folder/'record.json').exists() and (folder/'record.json').read_bytes()==(folder/'failed.json').read_bytes():
        (folder/'record.json').rename(folder/'primary.json')
    orig=run.source
    try:
        run.source=lambda _:path
        rec=run.archive(row,data)
    finally:run.source=orig
    if (folder/'missing.md').exists():(folder/'missing.md').rename(folder/'primary-missing.md')
    print(k,rec['finish_reason'],rec['words'])
if __name__=='__main__':
    subprocess.run(['sha256sum','--quiet','-c',P/'supplement.sha256'],cwd=ROOT,check=True)
    rows,data=run.check()
    allowed={x['key']:x for x in rows if eligible(x)}
    print('Eligible cases',list(allowed))
    for k in sys.argv[2:]:
        recover(allowed[k],data,sys.argv[1]=='--send')
