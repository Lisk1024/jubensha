import os,sys,json
from pathlib import Path
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parents[1]/'portability'))
import replay as r
base=r.packets()
old=(P.parent/'iteration-01/bundle.md').read_bytes()
new=(P.parent/'iteration-03/bundle.md').read_bytes()
pack={}
for arm,bundle in [('1',old),('3',new)]:
    pack[arm]={}
    for case,(prompt,grade) in base.items():
        pre,post=prompt.split(old)
        packet=pre+bundle+post
        assert packet.replace(bundle,old)==prompt
        pack[arm][case]=(packet,grade)
        print(arm,case,r.sha(packet),r.sha(post),flush=True)
if len(sys.argv)==1: sys.exit()
size=sys.argv[1]
model,cap={'27':('qwen3.6-27b','8192'),'35':('qwen4-35b-a3b','24576')}[size]
env=dict(os.environ,JUBENSHA_MODEL=model,JUBENSHA_MAX_TOKENS=cap)
assert r.config(env)[0].hostname=='cn-beijing.maas.qianwenaiapi.com'
dump=r.dump
def serialize(obj):
    if 'prompt_sha256' in obj:
        obj=dict(obj,prompt_sha256={k:r.sha(v[0]) for k,v in data.items()},paired_runner=r.sha(Path(__file__).read_bytes()))
    if size=='35' and ('prompt_sha256' in obj or 'messages' in obj):
        obj=dict(obj,enable_thinking=False)
    return dump(obj)
r.dump=serialize
for case,arm in [('V3','1'),('V3','3'),('V4','3'),('V4','1')]:
    data=pack[arm]
    batch='pilot03-'+size+'-'+arm
    trial=r.LOCAL/'runs'/batch/case
    if trial.exists():
        print('Preserved',trial)
        continue
    try: r.send(batch,case,data,env)
    except Exception as e:
        print(type(e).__name__)
        break
    assert json.loads((trial/'record.json').read_bytes())['model']==model
