from pathlib import Path
import re,json,sys,subprocess
p=Path(__file__).resolve().parent
for f in sorted(p.glob('????/rating.json')):
    k=f.parent.name
    g=f
    if k=="3533":
        g=f.with_name("clarified.json")
        rows=json.loads(f.read_bytes())
        assert rows[6]["id"]=="B2.2"
        rows[6].update(json.loads(f.with_name("clarification.json").read_bytes()))
        g.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+"\n")
    if k in ['2713','3534']:
        g=f.with_name('transcription.json')
        t=f.read_text().replace("\\'","'").replace('"players": 5',r'\"players\": 5')
        g.write_text(t)
    try: rows=json.loads(g.read_text())
    except json.JSONDecodeError as e:
        print(k,e,g.read_text()[e.pos-30:e.pos+50]); continue
    r=subprocess.run([sys.executable,'-B',p.parents[1]/'check.py',g],capture_output=True,text=True)
    if r.returncode: print(k,r.stderr[:140]);continue
    v=json.loads(r.stdout)
    print(k,*v['mean_dimensions'].values(),v['mean'],[i['id'] for i in rows if i['severity']=='critical'])
