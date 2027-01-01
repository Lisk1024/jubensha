"""Concise line index for manual extraction. This never creates a packet."""
from pathlib import Path
import re,sys
for k in sys.argv[1:]:
    f=Path(__file__).parent/k
    s=(f/('decoded.md' if (f/'decoded.md').exists() else 'output.md')).read_text()
    print(k,len(s.splitlines()))
    for i,l in enumerate(s.splitlines(),1):
        if re.search(r'^(?:#|\*\*(?:[A-E][. :]|C[-0-9]|Round|Phase|Player|Card|Role|Booklet)|\|\s*\*{0,2}C[-0-9])|SAY[- 0-9_]|mandatory|compulsory|must (?:read|say|share|show|announce)',l,re.I) or len(l)>2000:
            print(i,l[:84])
