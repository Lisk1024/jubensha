"""Offline descriptive tables on stdout. Use --csv for individual cells."""
import argparse
import csv
import hashlib
import json
import statistics as st
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from check import IDS, GROUPS, read_rating, require, unique

ARMS = 'S8+D S8 D S1 S7 without-E without-D without-M'.split()
TESTS = [('S8+D', 'S8', ['B4.3']), ('D', 'S1', ['B4.3']),
         ('S7', 'without-E', ['B3.3', 'B3.4']), ('S7', 'without-D', ['B4.3']),
         ('S7', 'without-M', ['B3.6', 'B5.1'])]


def load(path):
    return json.loads(path.read_bytes(), object_pairs_hook=unique)


def game(root, assignment, absent):
    row = {k: assignment[k] for k in ('key', 'block', 'draw', 'case', 'arm')}
    key = row['key']
    folder = root / key
    row.update(status='missing', failed=int((folder/'failed.json').exists()))
    if not (folder/'record.json').exists():
        return row
    rec = load(folder/'record.json')
    require(rec['request_sha256'] == assignment['request'], key+' request mismatch')
    usage = rec.get('usage') or {}
    row.update(started=rec.get('started'), ended=rec.get('ended'), http=rec.get('http'),
               finish=rec.get('finish_reason'), usage=json.dumps(usage, sort_keys=True),
               cached=(usage.get('prompt_tokens_details') or {}).get('cached_tokens'))
    if row['http'] != 200 or row['finish'] not in ('stop', 'length') or not (folder/'output.md').exists():
        return row
    data = (folder/'output.md').read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    words = len(data.decode().split())
    require(rec['model'] == 'qwen3.6-27b' and digest == rec['output_sha256']
            and words == rec['words'], key+' output mismatch')
    row.update(status='ungraded', words=words, sha256=digest)
    rating = next((folder/f for f in ('transcription.json', 'rating.json')
                   if (folder/f).exists()), None)
    if key in absent or not words:
        require(not rating, key+' no game has rating')
        row.update(status='no game', critical=1)
        scores = dict.fromkeys(IDS, 0)
    elif rating:
        scores = read_rating(rating)
        flags = [r['id'] for r in load(rating) if r['severity'] == 'critical']
        row.update(status='graded', grade=rating.name, critical=int(bool(flags)), flags=' '.join(flags))
    else:
        return row
    row.update(scores, total=sum(scores.values()))
    for group in GROUPS:
        row[group] = sum(scores[i] for i in IDS if i.startswith(group+'.'))
    return row


def read(root, absent):
    rows = [game(root, a, absent) for a in load(root/'schedule.json')]
    require(len(rows) == 48 and {(r['case'], r['arm'], r['draw']) for r in rows} ==
            {(c, a, d) for c in ('V3', 'V4') for a in ARMS for d in range(1, 4)}, 'schedule')
    require(set(absent) <= {r['key'] for r in rows if r['status'] == 'no game'}, 'no-game keys')
    seen = {}
    for row in rows:
        if 'sha256' in row:
            first = seen.setdefault(row['sha256'], row['key'])
            if first != row['key']:
                row['duplicate_of'] = first
    return rows


def line(*values):
    print('| ' + ' | '.join(map(str, values)) + ' |')


def table(header):
    print()
    line(*header.split())
    line(*(['---'] * len(header.split())))


def raw(rows, field):
    return ' '.join(str(r.get(field, '–')) for r in rows) or '–'


def passes(rows, field):
    values = [r[field] for r in rows if field in r]
    return f'{sum(values)}/{len(values)}' if values else '–'


def report(rows):
    print('# Ablation01 descriptive results\n')
    if any('total' not in r for r in rows):
        print('**Incomplete. Missing outcomes block conclusions.**\n')
    for flag in ('missing', 'ungraded', 'no game', 'length', 'failed'):
        matches = [r for r in rows if flag in (r['status'], r.get('finish'))
                   or (flag == 'failed' and r['failed'])]
        print(f'- {flag} ({len(matches)})', raw(matches, 'key'))
    print('- Exact repeats in schedule order', ', '.join(
        r['key']+'='+r['duplicate_of'] for r in rows if 'duplicate_of' in r) or 'none')
    print('\nFailed marks archived incidents even after supplementation. Repeats count. '
          'No game counts as zero and critical. Missing and ungraded cells have no score. '
          'Inspect depth and blind evidence separately before interpretation.')
    for case in ('V3', 'V4'):
        groups = {a: sorted((r for r in rows if r['case'] == case and r['arm'] == a),
                            key=lambda r: r['draw']) for a in ARMS}
        print('\n##', case)
        print('\nDraw order, sample SD and extra exact copies within each arm.')
        table('Arm Keys Scores Mean SD Range Critical B3 B4 B5 B4.3 B2.4 Words Length Repeats')
        for arm, group in groups.items():
            t = [r['total'] for r in group if 'total' in r]
            hashes = [r['sha256'] for r in group if 'sha256' in r]
            line(arm, raw(group, 'key'), raw(group, 'total'), f'{st.mean(t):.2f}' if t else '–',
                 f'{st.stdev(t):.2f}' if len(t)>1 else '–', f'{min(t)}–{max(t)}' if t else '–',
                 passes(group, 'critical'), *(raw(group, g) for g in ('B3','B4','B5')),
                 passes(group, 'B4.3'), passes(group, 'B2.4'), raw(group, 'words'),
                 sum(r.get('finish') == 'length' for r in group), len(hashes)-len(set(hashes)))
        print('\nLeft minus right by draw. W/T/L uses total score. Targets weight items '
              'equally. Complete pairs require two graded stop returns.')
        table('Contrast Target Set Draws ΔScores W/T/L MeanΔ ΔTarget ΔCritical')
        primary = []
        for left, right, items in TESTS:
            for complete in (False, True):
                pairs = [(a,b) for a,b in zip(groups[left], groups[right])
                         if all('total' in r and (not complete or
                                (r['status']=='graded' and r['finish']=='stop')) for r in (a,b))]
                diffs = [a['total']-b['total'] for a,b in pairs]
                target = [a[i]-b[i] for a,b in pairs for i in items]
                critical = [a['critical']-b['critical'] for a,b in pairs]
                if not complete and left in ('S8+D','D') and len(pairs)==3:
                    primary.append(st.mean(target))
                line(left+' − '+right, ', '.join(items), 'complete' if complete else 'scored',
                     raw([a for a,b in pairs], 'draw'), ' '.join(map(str,diffs)) or '–',
                     '/'.join(str(sum((d>0)-(d<0)==s for d in diffs)) for s in (1,0,-1)),
                     *(f'{st.mean(v):+.3f}' if v else '–' for v in (diffs,target,critical)))
        print('\nB4.3 (S8+D − S8) − (D − S1)',
              f'{primary[0]-primary[1]:+.3f}' if len(primary)==2 else 'unavailable')
        table('Passes '+' '.join(ARMS))
        for item in IDS:
            line(item, *(passes(group,item) for group in groups.values()))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--csv', action='store_true')
    parser.add_argument('--no-game', action='append', default=[], metavar='KEY',
                        help='documented refusal or correction only, repeat per key')
    args = parser.parse_args()
    rows = read(HERE, args.no_game)
    if args.csv:
        fields = ('key block draw case arm status failed started ended http finish words '
                  'sha256 duplicate_of cached usage grade total critical flags').split()
        writer = csv.DictWriter(sys.stdout, fields + list(GROUPS) + IDS, lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
    else:
        report(rows)
