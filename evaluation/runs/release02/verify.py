"""Rebuild all role packets and check the release against the raw archives."""
import alternate
import subprocess,sys,json,re
import relay
from relay import P,E,S,R,read,payload,auto,name

def check():
    subprocess.run([sys.executable,"-B",P/"route.py"],check=True)
    for file in ('F0','F1','case','alternate','route','locks','grades'):
        lines=(P/(file+'.sha256')).read_text()
        subprocess.run(['sha256sum','--quiet','-c','-'],input=lines.encode(),cwd=R,check=True)
    assert read(S/'final/output.md')==read(P/'x67/output.md')
    assert read(S/'final/input.md')==read(P/'x67/input.md')
    assert read(S/'report.md').endswith(read(P/'Q7.md'))
    settings=auto.profile()
    assert settings==json.loads(read(P/'profile.json'))
    for k in 'x67 z93 j16 k82 g26 a94 w36 n38 f87 e61 l54 q52 c69 h87 r26 v31'.split():
        folder=P/k
        data=alternate.payload(k) if k=='k82' else payload(k)
        assert read(folder/'message.in')==data
        launch=json.loads(read(folder/'launch.json'))
        assert launch['task_name']==k and settings['spawn'].items()<=launch.items()
        if len(data)>auto.PAGE_BYTES:
            assert f'the {len(list(auto.pages(data)))} numbered files' in launch['message']
        assert read(folder/name(k)).strip()
    subprocess.run([sys.executable,'-B',E/'check_submission.py'],check=True)
    for grade in ['n38','f87','e61']:
        file=next(x for x in (P/grade/'transcription.json',P/grade/'rating.json') if x.exists())
        subprocess.run([sys.executable,'-B',E/'check.py',file],stdout=subprocess.DEVNULL,check=True)
    subprocess.run([sys.executable,'-B',E/'check.py','--input',P/'l54/input.md'],stdout=subprocess.DEVNULL,check=True)
    assert read(P/'l54/input.md').strip() in read(P/'k82/answer.md')
    files=[next(x for x in (P/k/'transcription.json',P/k/'rating.json') if x.exists()) for k in ['r26','h87']]
    out=subprocess.check_output([sys.executable,'-B',E/'check.py',*[x.relative_to(R) for x in files]],cwd=R)
    assert json.loads(out)==json.loads(read(P/'scores.json'))
    print('Sixteen packets, provenance, five games and scores verified')
if __name__=='__main__':check()
