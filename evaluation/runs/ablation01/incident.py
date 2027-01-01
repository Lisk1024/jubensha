"""Retain a 503 attempt with no game. Never send any request."""
from run import P,check,sys,json,source,r
rows,_=check()
for k in sys.argv[1:]:
    row=next(x for x in rows if x['key']==k)
    src=source(row)
    rec=json.loads((src/'record.json').read_bytes())
    assert rec.get('http')==503 and not any((src/f).exists() for f in ['output.md','response.json'])
    assert r.sha((src/'request.json').read_bytes())==rec['request_sha256']==row['request']
    f=P/k
    f.mkdir(exist_ok=True)
    with (f/'failed.json').open('xb') as out:out.write((src/'record.json').read_bytes())
    if k=='c01':(f/'record.json').write_bytes((src/'record.json').read_bytes())
    (f/'missing.md').write_text('HTTP 503 before any game. Request verified. Keep the original attempt.\n')
    print(k,rec['started'],rec['ended'])
