"""Repeat01 baseline-only runner. Offline unless --send is given."""
from review import P,r,source,auto
import argparse,json,os

sequence='13 14 24 23 33 34'.split()
model='qwen3.6-27b'
def preflight():
    for line in (P/'F0.sha256').read_text().splitlines():
        digest,name=line.split('  ',1)
        if r.sha((P.parents[2]/name).read_bytes())!=digest:
            raise ValueError('Changed pin '+name)
    auto.profile()
    data=r.packets()
    pinned=json.loads((P.parent/'pilot07/requests.json').read_bytes())
    for case,(prompt,grade) in data.items():
        ref=next(row for row in pinned if row['trial']=='271'+case[-1])
        body=r.dump(dict(model=model,max_tokens=8192,messages=[dict(role='user',content=prompt.decode())]))
        assert ref['prompt_sha256']==r.sha(prompt) and ref['request_sha256']==r.sha(body)
    print('Verified S1 V3/V4 request hashes against Pilot07')
    return data,pinned

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--send',action='store_true')
    args=parser.parse_args()
    data,pinned=preflight()
    if not args.send:
        return
    env=dict(os.environ,JUBENSHA_MODEL=model,JUBENSHA_MAX_TOKENS='8192')
    url,_,_=r.config(env)
    if (url.hostname!='cn-beijing.maas.qianwenaiapi.com' or url.port not in (None,443)
        or url.path!='/compatible-mode/v1'):
        raise ValueError('Unexpected endpoint')
    for k in sequence:
        path=source(k)
        case='V'+k[1]
        if not path.exists():
            print(k,r.now(),'starting')
            r.send('repeat01-'+k[0],case,data,env)
        rec=json.loads((path/'record.json').read_bytes())
        ref=next(row for row in pinned if row['trial']=='271'+k[1])
        assert rec['request_sha256']==ref['request_sha256']==r.sha((path/'request.json').read_bytes())
        assert rec['model']==model and rec['finish_reason'] in ('stop','length')
        game=(path/'output.md').read_bytes()
        assert game.strip() and r.sha(game)==rec['output_sha256']
        assert r.sha(data[case][1]+game)==rec['evaluator_sha256']
        print(k,rec['words'],rec['finish_reason'])

if __name__=='__main__':
    main()
