"""Paired diagnostics including sensitivity to partial games."""
import csv
from statistics import mean
from analyse import HERE,ARMS,load
scores=list(csv.DictReader((HERE/'results.csv').open()))
notes={r['key']:r for r in csv.DictReader((HERE/'local.tsv').open(),delimiter='\t')}
assert len(scores)==30
print('# Internal01 evidence\n\nLocal denotes an inference that depends on a specific procedure, material or relationship. Recognition includes optical and identity tricks central to the account. These are coordinator judgments made with arm labels available. Zero for no game means no demonstrated mechanism. A dash marks unavailable evidence.\n')
print('|Cell|Case|Arm|Score|Local|Recognition|Reason|Records|\n|---|---|---|---|---|---|---|---|')
for r in scores:
 k=r['key']
 n=notes.get(k,{})
 assert n or r['status']=='missing'
 r.update(n)
 links=' · '.join(f'[{label}]({k}/{name})' for label,name in [('Output','output.md'),('Grade','rating.json'),('Transcription','transcription.json'),('Route','route.md'),('Packet','packet.md'),('Finding','finding.md'),('Comparison','comparison.md'),('Failure','failed.json')] if (HERE/k/name).exists())
 print('|','|'.join([k,r['case'],r['arm'],r['total'] or '–',r.get('local','–'),r.get('recognition','–'),r.get('reason','–'),links]),'|')
print('\n## Paired estimates\n\nEach contrast uses the same case and draw as S1. The sensitivity view removes the pair if either game is incomplete or not graded. The local column is the primary O check. K and T columns are equal-weight target differences.\n')
print('|Case|Arm minus S1|Set|Pairs|Total Δ|Local Δ|K Δ|T Δ|B4.3 Δ|Critical Δ|\n|---|---|---|---|---|---|---|---|---|---|')
for c in ['V3','V4']:
 for a in ARMS[1:]:
  def by(arm):return sorted([r for r in scores if r['case']==c and r['arm']==arm],key=lambda r:r['draw'])
  for full in [False,True]:
   pairs=[(x,y) for x,y in zip(by(a),by('S1')) if all(z['total'] and (not full or (z['finish']=='stop' and z['status']=='graded' and z['key'] not in {'c15'})) for z in (x,y))]
   def diff(ids):return f"{mean(int(x[i])-int(y[i]) for x,y in pairs for i in ids.split()):+.3f}" if pairs else '–'
   print('|','|'.join([c,a,'sensitivity' if full else 'available',str(len(pairs))]+[diff(ids) for ids in ['total','local','B5.1 B3.6','B3.3 B3.4','B4.3','critical']]),'|')
