"""Offline assembly only. Use S1 for every component excluded from a variant."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / 'iteration-01'
OLD = BASE / 'S1/jubensha'
NEW = HERE / 'S7/jubensha'
PATHS = re.findall(r'^--- (.+\.md) ---$', (BASE/'bundle.md').read_text(), re.M)
FILES = {'assets/timeline-template.md': 'E', 'assets/character-template.md': 'M',
         'references/clue-design.md': 'D', 'assets/evidence-matrix.md': 'D'}
STEPS = {'SKILL.md': {2:'E', 3:'M', 4:'D', 5:'D'},
         'references/consistency-checklist.md': {2:'E', 3:'M', 5:'D', 6:'D'}}
ARMS = {'S1':'', 'S7':'EDM', 'E':'E', 'D':'D', 'M':'M',
        'without-E':'DM', 'without-D':'EM', 'without-M':'ED'}


def component(path, arm):
    active = ARMS[arm]
    a, b = [(root/path).read_bytes() for root in (OLD, NEW)]
    if path in FILES:
        return b if FILES[path] in active else a
    left, right = a.splitlines(True), b.splitlines(True)
    assert len(left) == len(right)
    changed = set()
    for i, (x, y) in enumerate(zip(left, right)):
        if x == y:
            continue
        n = int(x.split(b'. ', 1)[0])
        assert y.startswith(f'{n}. '.encode()) and n not in changed
        assert not x.startswith(f'{n}. `'.encode())
        changed.add(n)
        if STEPS[path][n] in active:
            left[i] = y
    assert changed == set(STEPS.get(path, {}))
    return b''.join(left)


def bundle(arm):
    return b'\n\n'.join(f'--- {p} ---\n'.encode() + component(p, arm) for p in PATHS)


if __name__ == '__main__':
    import argparse, sys
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('arm', choices=ARMS)
    sys.stdout.buffer.write(bundle(parser.parse_args().arm))
