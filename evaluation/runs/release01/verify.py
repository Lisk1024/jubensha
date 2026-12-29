"""Rebuild all role packets and check the release against the raw archives."""
import subprocess,sys,json,re
import relay
from relay import P,E,S,R,read,payload,auto,name
S=relay.S=P/'submission'
def check():
    subprocess.run([sys.executable,"-B",P/"route.py"],check=True)
    for file in ('F0','F1','case','locks','grades'):
        lines=(P/(file+'.sha256')).read_text().replace('  submission/','  evaluation/runs/release01/submission/')
        subprocess.run(['sha256sum','--quiet','-c','-'],input=lines.encode(),cwd=R,check=True)
    assert read(S/'final/output.md')==read(P/'k92/output.md')
    assert read(S/'final/input.md')==read(P/'k92/input.md')
    assert read(S/'report.md').endswith(read(P/'Q7.md'))
    settings=auto.profile()
    assert settings==json.loads(read(P/'profile.json'))
    for k in 'k92 m47 t63 y27 b18 s72 p46 u39 d51 v28'.split():
        folder=P/k
        data=payload(k) if k!='y27' else payload('t63').replace(read(P/'brief.md'),read(P/'land.md'))
        assert read(folder/'message.in')==data
        launch=json.loads(read(folder/'launch.json'))
        assert launch['task_name']==k and settings['spawn'].items()<=launch.items()
        if len(data)>auto.PAGE_BYTES:
            assert f'the {len(list(auto.pages(data)))} numbered files' in launch['message']
        assert read(folder/name(k)).strip()
    assert len(list(S.rglob('*.md')))==10
    subprocess.run([sys.executable,'-B',E/'check.py','--input',P/'b18/input.md'],stdout=subprocess.DEVNULL,check=True)
    assert read(P/'b18/input.md').strip() in read(P/'y27/answer.md')
    files=[next(x for x in (P/k/'transcription.json',P/k/'rating.json') if x.exists()) for k in ['d51','u39']]
    out=subprocess.check_output([sys.executable,'-B',E/'check.py',*[x.relative_to(R) for x in files]],cwd=R)
    assert json.loads(out)==json.loads(read(P/'scores.json'))
    print('Ten packets, provenance, two games and scores verified')
if __name__=='__main__':check()
