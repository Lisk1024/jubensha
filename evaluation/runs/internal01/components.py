"""Partition exactly the three additions, keeping existing labels and whitespace."""
def bundle(m,versions,arm):
    opts={'S1':'','O':'O','K':'K','T':'T','S8':'OKT'}[arm]
    parts=[]
    for path in m.PATHS:
        old,new=versions[1][path],versions[8][path]
        x=old
        if path in ('SKILL.md','references/narrative-design.md'):
            if 'O' in opts:x=new
        elif path=='references/consistency-checklist.md':
            assert new.startswith(old+b'\nDuring the knowledge pass')
            knowledge, timeline=new[len(old):].strip().split(b' During timeline replay,')
            extra=([knowledge] if 'K' in opts else [])+([b'During timeline replay,'+timeline] if 'T' in opts else [])
            if extra:x=old+b'\n'+b' '.join(extra)+b'\n'
        else:assert old==new
        parts.append(f'--- {path} ---\n'.encode()+x)
    out=b'\n\n'.join(parts)
    if arm in ('S1','S8'):assert out==m.assemble(versions,arm)
    return out
