"""Produce the navigation table and descriptive checks without API calls."""
from analyse import HERE, read, load, ARMS, TESTS
from statistics import mean

rows=read(HERE,{'c31'})
print('# Evidence by scheduled cell\n')
print('Each linked grade shows the raw assessment. A separate transcription is linked where used. Blind comparisons use the locked first-seat route. Order below follows the original schedule. See [results](results.md) and [incidents](incidents.md).\n')
print('| Cell | Case | Arm | Draw | Words | Total | Evidence |')
print('|---|---|---|---|---|---|---|')
for r in rows:
    k=r['key']
    links=' · '.join(f'[{label}]({k}/{name})' for label,name in [
        ('Record','record.json'),('Initial failure','failed.json'),('Grade','rating.json'),
        ('Transcription','transcription.json'),('Route','route.md'),('Packet','packet.md'),
        ('Finding','finding.md'),('Comparison','comparison.md')] if (HERE/k/name).exists())
    print(f"| [{k}]({k}/output.md) | {r['case']} | {r['arm']} | {r['draw']} | {r['words']} | {r.get('total','–')} | {links} |")
print('\n## Usage across returned requests\n')
for key in ['prompt_tokens','completion_tokens','total_tokens']:
    print('-',key,sum(load(HERE/r['key']/'record.json')['usage'][key] for r in rows))
print('- Cache counts available for',sum(r['cached'] is not None for r in rows),'requests.')
print('- Unknown billing on three initial failed requests. Completion counts include provider-specific accounting.')
if any('total' not in r for r in rows):raise SystemExit()
print('\n## Sensitivity to missing game and incomplete endings\n')
print('Exclude c31 and both length stops. Compare only draws retained for both arms. These conditional subsets do not replace the planned estimates. Target values average the named items per game.\n')
print('| Case | Contrast | Targets | Pairs | Target difference | Total difference |')
print('|---|---|---|---|---|---|')
for c in ['V3','V4']:
    for a,b,items in TESTS:
        def subset(arm):
            return {r['draw']:r for r in rows if r['case']==c and r['arm']==arm and r['status']=='graded' and r['finish']=='stop'}
        l,h=subset(a),subset(b)
        ds=l.keys()&h.keys()
        def delta(keys):
            return mean(l[d][i]-h[d][i] for d in ds for i in keys)
        print(f"| {c} | {a} − {b} | {', '.join(items)} | {len(ds)} | {delta(items):+.3f} | {delta(['total']):+.2f} |")
