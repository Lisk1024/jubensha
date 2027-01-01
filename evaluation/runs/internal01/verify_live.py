"""Offline archive audit. Default checks available evidence. --complete requires 29 games and 59 receipts."""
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
    return run.check()


def interval(path, row):
    rec = load(path)
    require(rec['request_sha256'] == row['request'], f'{path} request')
    start, end = timestamp(rec['started']), timestamp(rec['ended'])
    require(start <= end, f'{path} timing')
    return start, end


def order(rows, originals, extras):
    for row in rows:
        if row['key'] not in originals: continue
        start=originals[row['key']][0]
        assert all(x['key'] in originals and originals[x['key']][1]<=start for x in rows if x['block']<row['block'])
        assert sum(a<=start<b for a,b in originals.values())<=3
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
        if k=='c19':
            require(r.sha(game)=='8491b6e3d72d9db34b9b970555cb159f815f6ff177eb9956f5a15c9b669162a2' and (folder/'no-game.md').exists() and not any((folder/file).exists() for file in ('rating.json','rate.json','transcription.json')), 'Invalid no-game')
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
    require(sorted(ranks) == sorted(x['rank'] for x in rows if x['key'] not in ['c19', 'c04', 'c12', 'c18', 'c26'])[:len(ranks)], 'Skipped grading rank')
    starts = [times[x['rate']][0] for x in sorted(rows, key=lambda x: x['rank']) if x['rate'] in times]
    require(starts == sorted(starts), 'Grade preparation order')
    if complete:
        require(games == 29 and len(times) == answers == 59 and len(originals)==30, 'Incomplete campaign')
    print('Complete' if complete else 'Partial', f'primary {len(originals)}/30, failed {failures}, '
          f'supplements {len(extra)}, games {games}/29, launches {len(relays)}, '
          f'answers {answers}, verified receipts {len(times)}/59')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--complete', action='store_true')
    args = parser.parse_args()
    audit(P, *preflight(), complete=args.complete)
    if (P / 'SHA256SUMS').exists():
        subprocess.run(['sha256sum', '--quiet', '-c', 'SHA256SUMS'], cwd=P, check=True)
