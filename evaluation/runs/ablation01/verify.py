"""Offline archive audit. Default checks available evidence. --complete requires 48 games and 96 receipts."""
import argparse
import io
import json
import re
import subprocess
from contextlib import redirect_stderr
from datetime import datetime
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import run
from run import P, ROOT, MODEL, auto, r
from parallel import waves
from check import read_rating, unique, require

ANSWERS = {'rate': 'rating.json', 'solve': 'finding.md', 'compare': 'comparison.md'}


def load(path):
    return json.loads(path.read_bytes(), object_pairs_hook=unique)


def timestamp(value):
    t = datetime.fromisoformat(value)
    require(t.tzinfo is not None, 'Missing time zone')
    return t


def preflight():
    if not __debug__:
        raise ValueError('Run without -O to enable pinned runner checks')
    for name in ('waves', 'recovery', 'supplement'):
        subprocess.run(['sha256sum', '--quiet', '-c', P / (name + '.sha256')],
                       cwd=ROOT, check=True)
    return run.check()


def interval(path, row):
    rec = load(path)
    require(rec['request_sha256'] == row['request'], f'{path} request')
    start, end = timestamp(rec['started']), timestamp(rec['ended'])
    require(start <= end, f'{path} timing')
    return start, end


def order(rows, originals, extras):
    prior = ['c01']
    for group in waves:
        current = []
        for arm in group:
            arm_keys = [x['key'] for x in rows if x['arm'] == arm and x['key'] != 'c01']
            previous = prior.copy()
            for k in arm_keys:
                if k in originals:
                    require(all(p in originals and originals[p][1] <= originals[k][0]
                                for p in previous), f'{k} primary order')
                previous.append(k)
            current.extend(arm_keys)
        prior.extend(current)
    if extras:
        require(len(originals) == len(rows) and
                max(end for _, end in originals.values()) <= min(start for start, _ in extras),
                'Premature supplement')
        for start, _ in extras:
            require(sum(a <= start < b for a, b in extras) <= 3, 'Supplement concurrency')


def lock(folder, filename, files):
    expected = ''.join(r.sha((folder / name).read_bytes()) + '  ' + name + '\n'
                       for name in files)
    require((folder / filename).read_bytes() == expected.encode(), f'{folder} {filename}')


def launch(path, profile, token, payload):
    # Regenerate the pinned helper's entire message in disposable scratch space.
    # Never follow paths supplied by an archived request.
    req = load(path)
    match = re.search(r'/tmp/relay-[a-z0-9_]+', req['message'])
    require(match, f'{path} relay')
    with TemporaryDirectory() as tmp, redirect_stderr(io.StringIO()):
        with patch.object(auto.dispatch.tempfile, 'mkdtemp', return_value=tmp):
            expected = auto.prepare(profile, token, payload)
        expected['message'] = expected['message'].replace(tmp, match[0])
        require(expected == req, f'{path} spawn arguments')
    return match[0]


def audit(root, rows, data, complete=False):
    log = load(root / 'delivery.json') if (root / 'delivery.json').exists() else {}
    profile = auto.profile()
    originals, extra, ranks, times = {}, [], [], {}
    games = answers = failures = 0
    relays = set()
    expected_keys = {x['key'] for x in rows}
    require(all(f.name in expected_keys for f in root.glob('c[0-9]*') if f.is_dir()),
            'Unexpected cell directory')
    for row in rows:
        k = row['key']
        folder = root / k
        gamefile = folder / 'output.md'
        record = folder / 'record.json'
        failed = folder / 'failed.json'
        second = folder / 'failed-supplement.json'
        if failed.exists():
            failures += 1
            originals[k] = interval(failed, row)
            primary = load(failed)
            note = folder / ('primary-missing.md' if gamefile.exists() else 'missing.md')
            reason = 'HTTP 503' if primary.get('http') == 503 else 'Read timeout before HTTP headers'
            require(primary['status'] == 'incomplete' and primary.get('http') in (503, None)
                    and reason in note.read_text() and 'output_sha256' not in primary,
                    f'{k} primary failure')
            copies = [folder / 'primary.json']
            if not gamefile.exists():
                copies.append(record)
            for copy in copies:
                if copy.exists():
                    require(copy.read_bytes() == failed.read_bytes(), f'{k} primary copy')
            if second.exists():
                extra.append(interval(second, row))
                require(not gamefile.exists() and load(second).get('http') != 200,
                        f'{k} conflicting supplement')
        else:
            require(not any((folder / name).exists() for name in
                            ('missing.md', 'primary-missing.md', 'primary.json', second.name)),
                    f'{k} missing failure record')
        if not gamefile.exists():
            require(not record.exists() or failed.exists(), f'{k} record without game')
            require(not any((folder / name).exists() for name in
                            [*ANSWERS.values(), *(x + '.json' for x in ANSWERS), 'transcription.json']),
                    f'{k} review without game')
            continue
        when = interval(record, row)
        if failed.exists():
            extra.append(when)
        else:
            originals[k] = when
        rec = load(record)
        game = gamefile.read_bytes()
        grade = data[k][1] + game
        require(rec['model'] == MODEL and rec['http'] == 200 and
                (rec['finish_reason'], rec['status']) in [('stop', 'returned'), ('length', 'review')]
                and re.fullmatch('[0-9a-f]{64}', rec['response_sha256']), f'{k} provider record')
        require(game.strip() and rec['words'] == len(game.decode().split()) and
                r.sha(game) == rec['output_sha256'] and r.sha(grade) == rec['evaluator_sha256'],
                f'{k} game or evaluator')
        if k == 'c31':
            require(r.sha(game)=='1c2389bcc020e0ff0609da4449bd2f93589a1ffd37853a1489b956543c9c8bbd'
                    and (folder/'no-game.md').is_file() and not (folder/'rate.json').exists()
                    and not (folder/'rating.json').exists(), 'c31 no game')
            continue
        games += 1
        for role, name in ANSWERS.items():
            request = folder / (role + '.json')
            answer = folder / name
            if not request.exists():
                require(not answer.exists(), f'{k} orphan {name}')
                continue
            require(role in row, f'{k} unexpected {role}')
            token = row[role]
            if role == 'rate':
                ranks.append(row['rank'])
                payload = grade
            else:
                lock(folder, 'route.sha256', ['output.md', 'route.md', 'packet.md'])
                instruction = b'Blind Solver' if role == 'solve' else b'Comparison reviewer'
                parts = [r.role(b'Common instruction'), r.role(instruction),
                         (folder / 'packet.md').read_bytes()]
                if role == 'compare':
                    lock(folder, 'finding.sha256', ['route.sha256', 'finding.md'])
                    parts.extend([(folder / 'finding.md').read_bytes(), game])
                payload = b'\n\n'.join(parts)
            relay = launch(request, profile, token, payload)
            require(relay not in relays, f'{k} reused relay')
            relays.add(relay)
            if not answer.exists():
                continue
            raw = answer.read_bytes()
            require(raw.strip(), f'{answer} empty')
            answers += 1
            if role == 'rate':
                transcription = folder / 'transcription.json'
                read_rating(transcription if transcription.exists() else answer)
            if token not in log:
                continue
            entry = log.pop(token)
            require((entry['cell'], entry['role'], entry['packet'], entry['answer']) ==
                    (k, role, r.sha(payload), r.sha(raw)), f'{k} {role} receipt')
            start, end = timestamp(entry['prepared']), timestamp(entry['answered'])
            require(when[1] <= start <= end, f'{k} {role} timing')
            times[token] = (start, end)
            if role == 'compare' and row['solve'] in times:
                require(times[row['solve']][1] <= start, f'{k} comparison before finding')
        require(not (folder / 'transcription.json').exists() or (folder / 'rating.json').exists(),
                f'{k} orphan transcription')
    order(rows, originals, extra)
    require(not log, 'Unmatched receipts')
    require(sorted(ranks) == sorted(x['rank'] for x in rows if x['key']!='c31')[:len(ranks)], 'Skipped grading rank')
    starts = [times[x['rate']][0] for x in sorted(rows, key=lambda x: x['rank']) if x['rate'] in times]
    require(starts == sorted(starts), 'Grade preparation order')
    if complete:
        require(games == 47 and len(times) == answers == 95 and len(originals)==48, 'Incomplete campaign')
    print('Complete' if complete else 'Partial', f'primary {len(originals)}/48, failed {failures}, '
          f'supplements {len(extra)}, games {games}/47, launches {len(relays)}, '
          f'answers {answers}, verified receipts {len(times)}/95')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--complete', action='store_true')
    args = parser.parse_args()
    audit(P, *preflight(), complete=args.complete)
    if (P / 'SHA256SUMS').exists():
        subprocess.run(['sha256sum', '--quiet', '-c', 'SHA256SUMS'], cwd=P, check=True)
