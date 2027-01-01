"""Record role receipts while local scratch folders are available."""
from roles_runner import P,r,answers,json,re,Path
from datetime import datetime,timezone
def stamp(path):
    return datetime.fromtimestamp(path.stat().st_mtime,timezone.utc).isoformat()
path=P/'delivery.json'
log=json.loads(path.read_bytes()) if path.exists() else {}
for row in json.loads((P/'schedule.json').read_bytes()):
    f=P/row['key']
    for role,file in answers.items():
        if not (f/file).exists() or row[role] in log:continue
        launch=f/(role+'.json')
        req=json.loads(launch.read_bytes())
        folder=Path(re.search('/tmp/relay-[a-z0-9_]+',req['message'])[0])
        out=folder/'answer.out'
        assert out.read_bytes()==(f/file).read_bytes()
        log[row[role]]=dict(cell=f.name,role=role,prepared=stamp(launch),answered=stamp(out),
            packet=r.sha((folder/'message.in').read_bytes()),answer=r.sha(out.read_bytes()))
tmp=P/'delivery.tmp'
tmp.write_bytes(r.dump(log))
tmp.replace(path)
print(len(log),'receipts')
