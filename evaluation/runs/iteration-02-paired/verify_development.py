"""Offline integrity check for the six P3d development trials through node 7."""
import csv
import hashlib
import json
import runpy
from pathlib import Path

HERE = Path(__file__).resolve().parent
EVAL = HERE.parents[1]
ROOT = EVAL.parent


def sha(data):
    return hashlib.sha256(data).hexdigest()


def role(name):
    text = (EVAL / 'roles.md').read_bytes()
    return text.split(b'## ' + name + b'\n\n')[1].split(b'\n##')[0].strip()


def verify():
    for manifest in [HERE/'F0.sha256', EVAL/'freeze.sha256', EVAL/'astra.sha256']:
        for line in manifest.read_text().splitlines():
            digest, name = line.split('  ')
            assert sha((ROOT/name).read_bytes()) == digest, name
    check = runpy.run_path(str(EVAL/'check.py'))
    check['preflight']()
    config = json.loads((EVAL/'astra.json').read_bytes())['spawn']
    common = role(b'Common instruction')
    cases = (ROOT/'docs/WORKFLOW.md').read_bytes()
    rows = [r for r in csv.DictReader((HERE/'runs.csv').read_text().splitlines())
            if r['split'] == 'development']
    assert [r['trial'] for r in rows] == 'q37 m82 h54 w19 f63 n28'.split()
    children = set()
    invalid = []
    times = {'gen': [], 'rate': []}
    for i, row in enumerate(rows):
        t = row['trial']
        folder = HERE/t
        case = 'T' + str(i//2 + 1)
        arm = '122112'[i]
        assert row['condition'] == 'S'+arm and row['case'] == case
        assert row['model'] == config['model'] and row['effort'] == config['reasoning_effort']
        assert row['revision'] == {'1':'0cc3e8a', '2':'e024bf0'}[arm]
        request = (folder/'input.md').read_bytes()
        check['check_input'](request.decode())
        assert request == cases.split(b'### '+case.encode()+b' ')[1].split(b'```json\n')[1].split(b'\n```')[0]
        source = HERE.parent / ('iteration-01/bundle.md' if arm == '1' else 'iteration-02/assembled.md')
        instructions = b'\n\n'.join([common, role(b'Generator wrapper'), source.read_bytes()])
        game = (folder/'output.md').read_bytes()
        assert sha(instructions) == row['instructions_sha256']
        assert sha(request) == row['input_sha256'] and sha(game) == row['output_sha256']
        messages = [instructions+b'\n\n'+request,
                    b'\n\n'.join([common,role(b'Evaluator'),(EVAL/'rubric.md').read_bytes(),request,game])]
        events = list(csv.DictReader((folder/'events.csv').read_text().splitlines()))
        tasks = ['gen', 'rate']
        files = ['output.md', 'rating-01.json']
        if t == 'n28':
            tasks.append('replacement')
            files.append('rating-02.json')
            messages.append(messages[1])
            assert events[2]['utc'] > events[1]['utc']
            assert events[1]['response_sha256'] == 'eaf09af0cc82cd3af69ec5e4df3e439bfbd89a72a592cc0ceba245207a167caa'
            try:
                check['read_rating'](folder/'rating-01.json')
            except ValueError as exc:
                assert str(exc).endswith('B3.3 pass labels')
                print('n28 original excluded:', exc)
            else:
                raise ValueError('Expected the archived invalid n28 grade')
        assert len(events) == len(tasks) and events[0]['utc'] == row['utc']
        for event, task, msg, filename in zip(events, tasks, messages, files):
            launch = json.loads((folder/(task+'-dispatch.json')).read_bytes())
            assert all(launch[k] == v for k,v in config.items())
            assert event['child'] == launch['task_name'] and event['child'] not in children
            children.add(event['child'])
            assert event['role'] == task and event['response'] == filename
            assert event['message_sha256'] == sha(msg)
            assert event['response_sha256'] == sha((folder/filename).read_bytes())
            times['gen' if task == 'gen' else 'rate'].append(event['utc'])
        try:
            scores = check['read_rating'](folder/files[-1])
        except ValueError as exc:
            invalid.append(str(exc))
            print(t, 'pending review', exc)
        else:
            print(t, case, row['condition'], len(game.decode().split()), 'words', sum(scores.values()), '/30')
    assert max(times['gen']) <= min(times['rate'])
    print(len(children), 'distinct dispatches verified')
    if invalid:
        raise SystemExit(f'{len(invalid)} invalid raw rating(s). No complete comparison.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without Python optimisation.')
    verify()
