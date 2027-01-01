"""Block scheduler. Never re-send a started cell."""
from concurrent.futures import ThreadPoolExecutor
from threading import Event
from run import *
stop=Event()
def send(row):
    k=row['key']
    f=P/k
    src=source(row)
    if stop.is_set() or (P/'HOLD').exists():return
    if src.exists():
        if (f/'failed.json').exists():return
        archive(row,data)
        return
    try:
        check()
        assert not f.exists()
        print(k,r.now(),'start',flush=True)
        import importlib.util
        spec=importlib.util.spec_from_file_location("local_replay",r.__file__)
        runner=importlib.util.module_from_spec(spec)
        spec.loader.exec_module(runner)
        runner.PINS={row["case"]:row["prompt"]}
        runner.send('internal01-'+k,row['case'],{row['case']:data[k]},env)
        rec=archive(row,data)
        print(k,rec['finish_reason'],rec['words'],flush=True)
    except Exception as exc:
        stop.set()
        (P/'HOLD').touch()
        print(k,type(exc).__name__,flush=True)
        if (src/'record.json').exists():
            raw=(src/'record.json').read_bytes()
            rec=json.loads(raw)
            if rec.get('ended') and not (src/'response.json').exists() and not (src/'output.md').exists():
                f.mkdir(exist_ok=True)
                (f/'failed.json').write_bytes(raw)
                (f/'missing.md').write_text(str(rec.get('http','No HTTP status'))+' '+type(exc).__name__+'\n')
        raise
if __name__=='__main__':
    assert __debug__ and sys.argv[1:]==['--send']
    rows,data=check()
    assert 'approval.md' in (P/'F0.sha256').read_text()
    env=dict(os.environ,JUBENSHA_MODEL=MODEL,JUBENSHA_MAX_TOKENS='8192')
    url,_,_=r.config(env)
    assert url.hostname=='cn-beijing.maas.qianwenaiapi.com' and url.port in (None,443) and url.path=='/compatible-mode/v1'
    with ThreadPoolExecutor(3) as pool:
        for b in range(1,7):
            group=[x for x in rows if x['block']==b]
            list(pool.map(send,group))
            if stop.is_set() or (P/'HOLD').exists():sys.exit(1)
