"""Run with python3 -B from a clean LF checkout. No relay files needed."""
import csv
import hashlib
import json
import runpy
from pathlib import Path

HERE = Path(__file__).resolve().parent
EVAL = HERE.parents[1]
ROOT = EVAL.parent
check = runpy.run_path(str(EVAL / 'check.py'))
profile = json.loads((EVAL / 'astra.json').read_bytes())['spawn']
children = set()
times = {}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def role(name):
    return (EVAL / 'roles.md').read_bytes().split(
        b'## ' + name + b'\n\n')[1].split(b'\n##')[0].strip()


def verify_events(folder, expected):
    events = list(csv.DictReader((folder / 'events.csv').read_text().splitlines()))
    assert [e['role'] for e in events] == list(expected)
    for e in events:
        task = e['role']
        cfg = json.loads((folder / (task + '-dispatch.json')).read_bytes())
        assert all(cfg[k] == v for k, v in profile.items())
        assert cfg['task_name'] == e['child'] and e['child'] not in children
        children.add(e['child'])
        filename, message = expected[task]
        assert e['response'] == filename and sha(message) == e['message_sha256']
        assert sha((folder / filename).read_bytes()) == e['response_sha256']
        times.setdefault(task, []).append(e['utc'])
    return events[0]['utc']


if not __debug__:
    raise SystemExit('Assertions must be enabled')
for manifest in [HERE/'F0.sha256', HERE/'cases.sha256', EVAL/'freeze.sha256',
                 EVAL/'astra.sha256', HERE/'locks.sha256']:
    for line in manifest.read_text().splitlines():
        digest, name = line.split('  ')
        assert sha((ROOT/name).read_bytes()) == digest, name
common = role(b'Common instruction')
for case in ['V3', 'V4']:
    folder = HERE / case
    verify_events(folder, {'design': ('design.md', (folder/'brief.md').read_bytes())})
    request = (folder/'input.md').read_bytes()
    assert request in (folder/'design.md').read_bytes()
    check['check_input'](request.decode())

rows = list(csv.DictReader((HERE/'runs.csv').read_text().splitlines()))
assert [r['trial'] for r in rows] == ['b75', 'x46', 'j92', 'r31']
for r, arm, case in zip(rows, '1221', ['V3','V3','V4','V4']):
    folder = HERE / r['trial']
    assert r['condition'] == 'S'+arm and r['case'] == case
    assert r['revision'] == ('0cc3e8a' if arm == '1' else 'e024bf0')
    assert r['model'] == profile['model'] and r['effort'] == profile['reasoning_effort']
    request = (folder/'input.md').read_bytes()
    assert request == (HERE/case/'input.md').read_bytes()
    source = HERE.parent / ('iteration-01/bundle.md' if arm == '1' else 'iteration-02/assembled.md')
    join = b'\n\n'.join
    instructions = join([common, role(b'Generator wrapper'), source.read_bytes()])
    game = (folder/'output.md').read_bytes()
    assert sha(instructions) == r['instructions_sha256']
    assert sha(request) == r['input_sha256'] and sha(game) == r['output_sha256']
    grade = join([common, role(b'Evaluator'), (EVAL/'rubric.md').read_bytes(), request, game])
    expected = {'gen': ('output.md', join([instructions, request])), 'rate': ('rating-01.json', grade)}
    accepted = folder/'rating-01.json'
    if folder.name == 'r31':
        try:
            check['read_rating'](accepted)
        except json.JSONDecodeError:
            pass
        else:
            raise ValueError('Missing original malformed r31 review')
        expected['replacement'] = ('rating-02.json', grade)
        accepted = folder/'rating-02.json'
    if folder.name == 'j92':
        failed = json.loads((folder/'failed-dispatch.json').read_bytes())
        assert failed['task_name'] == 'z63' and all(failed[k] == v for k,v in profile.items())
        assert sha(grade) == 'e7285a37ddbe82ccf58561c1275e181acc6da2bfe900ff5cf9c46f5add701a11'
    if case == 'V4':
        packet = (folder/'packet.md').read_bytes()
        finding = (folder/'solver.md').read_bytes()
        expected['solve'] = ('solver.md', join([common, role(b'Blind Solver'), packet]))
        expected['compare'] = ('comparison.md', join([common, role(b'Comparison reviewer'), packet, finding, game]))
    assert verify_events(folder, expected) == r['utc']
    scores = check['read_rating'](accepted)
    print(folder.name, case, r['condition'], len(game.decode().split()), 'words', sum(scores.values()), '/30')
assert max(times['replacement']) <= min(times['solve'])
for before, after in zip(['design','gen','rate','solve'], ['gen','rate','solve','compare']):
    assert max(times[before]) <= min(times[after])
print(len(children), 'distinct dispatches verified')
