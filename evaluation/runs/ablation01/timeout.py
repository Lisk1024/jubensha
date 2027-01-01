"""Coordinator record after operator confirms read timeout while waiting for HTTP headers."""
from run import P,check,sys,json,source,r
rows,_=check()
for k in sys.argv[1:]:
    row=next(x for x in rows if x['key']==k)
    src=source(row)
    raw=(src/'record.json').read_bytes()
    rec=json.loads(raw)
    assert rec['status']=='incomplete' and 'http' not in rec and rec.get('ended')
    assert not any((src/f).exists() for f in ['output.md','response.json','evaluator.md'])
    assert r.sha((src/'request.json').read_bytes())==rec['request_sha256']==row['request']
    f=P/k
    f.mkdir(exist_ok=True)
    with (f/'failed.json').open('xb') as out:out.write(raw)
    (f/'missing.md').write_text('Read timeout before HTTP headers. No response received. Server-side billing unknown.\n')
    print(k,rec['started'],rec['ended'])
