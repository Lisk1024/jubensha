"""Coordinator transport for iteration 01. Never shipped with a Skill."""
import hashlib
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BOX = Path('/workspace/relay01')


def read(path):
    return path.read_text(encoding='utf-8')


def put(path, data):
    with path.open('x', encoding='utf-8') as f:
        f.write(data)


def digest(data):
    return hashlib.sha256(data.encode()).hexdigest()


def role(title):
    return read(ROOT/'evaluation/roles.md').split('## '+title+'\n\n')[1].split('\n##')[0].strip()


def request(case):
    text = read(ROOT/'docs/WORKFLOW.md').split('### '+case+' ·')[1]
    return re.search(r'```json\n(.*?)\n```', text, re.S)[1]


def instructions(arm):
    if arm == 'P':
        source = role('Plain prompt')
    elif arm == 'S0':
        source = read(ROOT/'submission/jubensha/SKILL.md')
        assert digest(source) == 'cacb991f69e5aea1393116d64657ad778f23ab8e0a7470b50ea7c9d926018c3d'
    elif arm == 'S1':
        source = read(HERE/'bundle.md')
    else:
        raise ValueError(arm)
    return '\n\n'.join([role('Common instruction'), role('Generator wrapper'), source])


def packet(trial, task, arm=None):
    folder = HERE/trial
    if task == 'gen':
        return instructions(arm)+'\n\n'+read(folder/'input.md')
    args = {
        'rate': ['Evaluator', ROOT/'evaluation/rubric.md', folder/'input.md', folder/'output.md'],
        'solve': ['Blind Solver', folder/'packet.md'],
        'match': ['Comparison reviewer', folder/'packet.md', folder/'solver.md', folder/'output.md']
    }[task]
    return '\n\n'.join([role('Common instruction'), role(args[0]), *(read(p) for p in args[1:])])


if __name__ == '__main__':
    token, trial, task, *rest = sys.argv[1:]
    if task == 'gen':
        (HERE/trial).mkdir()
        put(HERE/trial/'input.md', request(rest[1]))
    msg = packet(trial, task, *rest[:1])
    put(BOX/(token+'.in'), msg)
    print(token, trial, len(msg), digest(msg))
