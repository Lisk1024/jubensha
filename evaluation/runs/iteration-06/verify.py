"""Offline integrity and finite counterexample checks. No model calls."""
import re, hashlib
from pathlib import Path
D=Path(__file__).resolve().parent
def check(ok,msg):
    if not ok: raise ValueError(msg)
for row in (D/'S6.sha256').read_text().splitlines():
    h,p=row.split('  ')
    check(hashlib.sha256((D/p).read_bytes()).hexdigest()==h,p)
b=(D/'bundle.md').read_bytes()
names=re.findall(rb'^--- (.+\.md) ---$',b,re.M)
root=D/'S6/jubensha'
check(len(set(names))==len(names)==7 and {p.relative_to(root).as_posix().encode() for p in root.rglob('*') if p.is_file()}==set(names),'file set')
check(b==b'\n\n'.join(b'--- '+n+b' ---\n'+(root/n.decode()).read_bytes() for n in names),'assembly')
check(b.split(b'## 2.')[0]==(D.parent/'iteration-01/bundle.md').read_bytes().split(b'## 2.')[0],'input')
check(re.findall(rb'^### ([A-E])\.',b,re.M)==list(map(str.encode,'ABCDE')),'parts')
# Constructed local hypotheses only. Each tuple is a predicted observation.
# 2754: one operator, occupants at start, maximum occupants throughout.
# 3554: key borrowed, person present, independent observed cause.
cases=[
    ([(1,1,1),(1,1,2)],(1,1,1)),
    ([(True,True,'elbow'),(True,True,'other')],(True,True,'elbow'))]
for worlds,target in cases:
    def count(indices):
        return sum(all(w[i]==target[i] for i in indices) for w in worlds)
    for evidence,expected in [([0],2),([0,1],2),([0,1,2],1),([0,1],2)]:
        check(count(evidence)==expected,'counterexample')
print('PASS: seven files, assembly, contract, A-E, eight synthetic checks')
