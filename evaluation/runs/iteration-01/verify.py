"""Check this archived campaign from its checkout. No inference or network access."""
import csv
import hashlib
import json
import re
import runpy

from relay import HERE, ROOT, digest, instructions, packet, read, request


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_packet(path):
    source = read(path/'output.md').splitlines()
    trace = read(path/'trace.md')
    blocks = []
    for key, label, ranges in re.findall(r'^\| (P\d+) \| (.*?) \| (.*?) \|$', trace, re.M):
        chunks = []
        for span in ranges.split(', '):
            start, stop = map(int, span.split('–'))
            assert 1 <= start <= stop <= len(source)
            chunks.append('\n'.join(source[start-1:stop]))
        blocks.append(f'### {key} · {label}\n\n' + '\n\n'.join(chunks))
    assert blocks and '\n\n'.join(blocks)+'\n' == read(path/'packet.md')
    assert sha(path/'packet.md') in trace


def verify():
    validate = runpy.run_path(str(ROOT / 'evaluation/check.py'))
    preflight = validate['preflight']()
    manifest = ROOT / 'evaluation/freeze.sha256'
    assert sha(manifest) == 'cf5bd14dfdf0db9e513c98a0ed35278114ab1db774595a5b8ef25b88c7666a37'
    assert sha(HERE/'S1.sha256') == '4d43b41fb76e5df765de92250f16e72916d3844f6541a2879dfbf03d1896e6e4'
    for base, pin in [(ROOT, manifest), (HERE, HERE/'S1.sha256')]:
        for line in read(pin).splitlines():
            expected, name = line.split('  ')
            assert sha(base/name) == expected, name

    s1 = HERE/'S1/jubensha'
    order = ['SKILL.md'] + re.findall(r'^\d+\. `([^\x60]+\.md)`', read(s1/'SKILL.md'), re.M)
    assert len(order) == len(set(order)) == 7
    assert {s1/name for name in order} == {p for p in s1.rglob('*') if p.is_file()}
    assert read(HERE/'bundle.md') == '\n\n'.join(
        f'--- {name} ---\n'+read(s1/name) for name in order)

    ids, children, cases = set(), set(), set()
    sent = received = 0
    results = {}
    trials = list(csv.DictReader(read(HERE/'runs.csv').splitlines()))
    for row in trials:
        t, case, arm = row['trial'], row['case'], row['condition']
        path = HERE/t
        assert t not in ids and (case, arm) not in cases
        ids.add(t)
        cases.add((case, arm))
        assert sha(path/'input.md') == row['input_sha256'] == digest(request(case))
        assert sha(path/'output.md') == row['output_sha256']
        assert digest(instructions(arm)) == row['instructions_sha256']
        assert row['status'] == 'complete'
        assert row['split'] == ('validation' if case.startswith('V') else
                                'repair' if arm == 'S1' else 'dev')
        validate['check_input'](read(path/'input.md'))
        events = list(csv.DictReader(read(path/'events.csv').splitlines()))
        assert events[0]['role'] == 'gen' and events[0]['utc'] == row['utc']
        roles = ['gen','rate'] + (['solve','match'] if case == 'V2' else [])
        assert sorted(e['role'] for e in events) == sorted(roles), t
        files = dict(gen='output.md', rate='rating-01.json', solve='solver.md', match='comparison.md')
        for event in events:
            task = event['role']
            assert event['child'] not in children
            children.add(event['child'])
            message = packet(t, task, arm)
            assert digest(message) == event['message_sha256'], (t,task)
            assert event['response'] == files[task]
            assert sha(path/files[task]) == event['response_sha256'], (t,task)
            sent += len(message.encode())
            received += (path/files[task]).stat().st_size
        if case == 'V2':
            check_packet(path)
            assert [e['role'] for e in events if e['role'] != 'rate'] == ['gen','solve','match']
        stored = read(path/'review.md').split('```json\n')[1].split('```')[0]
        summary = validate['summarize']([path/'rating-01.json'])
        summary['ratings'] = [f'{t}/rating-01.json']
        assert json.loads(stored) == {**preflight, **summary}, t
        total = summary['mean']
        if case.startswith('V'):
            critical = any(item['severity'] == 'critical' for item in json.loads(read(path/'rating-01.json')))
            results[case, arm] = (critical, total)
        print(t, case, arm, len(read(path/'output.md').split()), 'words', total, '/30')
    assert cases == ({(c,'S0') for c in ['T1','T2','T3']} | {('T3','S1')}
                     | {(c,a) for c in ['V1','V2'] for a in ['P','S0','S1']})
    ranks = []
    for arm in ['P', 'S0', 'S1']:
        critical, totals = zip(*(results[c, arm] for c in ['V1', 'V2']))
        mean = sum(totals)/2
        print(arm, 'validation mean', mean, 'games with critical failures', sum(critical))
        if arm != 'P':
            ranks.append((sum(critical), -mean, arm))
    print('Selected', min(ranks)[2])
    print(len(ids), 'trials,', len(children), 'roles, UTF-8 bytes in/out:', sent, received)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without Python optimisation to enable assertions.')
    verify()
