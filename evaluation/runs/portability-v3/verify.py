"""Check the three archived review messages, response bytes and model requests."""
import csv, hashlib, json, sys
from pathlib import Path
root = Path(__file__).resolve().parent
ev = root.parents[1]
sys.path.insert(0, str(ev / 'portability'))
import replay
read = lambda name: (root / name).read_bytes()
sha = lambda data: hashlib.sha256(data).hexdigest()
assert sha(read('output.md')) == '2eb4047f4cdf264e4baf69820b88febea38c109c1e5f7bd6b6204d1103b0a1ec'
assert read('input.md') == (ev / 'runs/validation-02/V3/input.md').read_bytes()
common = replay.role(b'Common instruction')
messages = {
    'rate': replay.packets()['V3'][1] + read('output.md'),
    'solve': b'\n\n'.join([common, replay.role(b'Blind Solver'), read('packet.md')]),
    'compare': b'\n\n'.join([common, replay.role(b'Comparison reviewer'), read('packet.md'), read('finding.md'), read('output.md')])
}
profile = json.loads((ev / 'astra.json').read_bytes())['spawn']
rows = list(csv.DictReader(read('events.csv').decode().splitlines()))
assert len({row['child'] for row in rows}) == 3
for role, row in zip(messages, rows, strict=True):
    request = json.loads(read(role+'.json'))
    assert all(request[k] == v for k,v in profile.items())
    assert request['task_name'] == row['child'] and row['role'] == role
    assert sha(messages[role]) == row['message_sha256']
    assert sha(read(row['response'])) == row['response_sha256']
print('Three review packets and responses verified.')
