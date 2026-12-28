"""Single 503 exception. Use --send only after every primary attempt ended."""
import json,sys
from pathlib import Path
import run,review

original=review.source
def failed(k):
    folder=original(k)
    rec=json.loads((folder/'record.json').read_bytes())
    if rec.get('http')!=503:
        return False
    assert rec.get('ended') and rec['status']=='incomplete'
    assert not any((folder/name).exists() for name in ('response.json','output.md','evaluator.md'))
    assert rec['request_sha256']==review.r.sha((folder/'request.json').read_bytes())
    return True

def selected(k):
    if failed(k):
        return original(k).parent.parent/('repeat01-recovery-'+k[0])/original(k).name
    return original(k)

if __name__=='__main__':
    data,refs=run.preflight()
    pending=[]
    for k in run.sequence:
        if failed(k):
            f=review.P/k
            f.mkdir(exist_ok=True)
            raw=(original(k)/'record.json').read_bytes()
            assert json.loads(raw)['request_sha256']==next(x['request_sha256'] for x in refs if x['trial']=='271'+k[1])
            log=f/'failed.json'
            if log.exists(): assert log.read_bytes()==raw
            else: log.write_bytes(raw)
            pending.append(k)
        else:
            assert (original(k)/'output.md').exists()
    print('503 cells',pending)
    if pending and '--send' in sys.argv:
        run.sequence=pending
        run.source=selected
        send=review.r.send
        def retry(batch,*args):
            return send(batch.replace('repeat01-','repeat01-recovery-'),*args)
        review.r.send=retry
        run.main()
