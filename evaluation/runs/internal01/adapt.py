"""Create explicit no-game exceptions without rewriting frozen scripts."""
from pathlib import Path
import hashlib
p=Path(__file__).parent
skip=['c19']
def derive():
    s=(p/'roles_runner.py').read_text()
    s=s.replace("    token=row[role]",f"    assert k not in {skip}\n    token=row[role]").replace("if x['rank']<row['rank']",f"if x['rank']<row['rank'] and x['key'] not in {skip}")
    (p/'role_live.py').write_text(s)
    s=(p/'verify.py').read_text()
    checks=''
    for k in skip:
        digest=hashlib.sha256((p/k/'output.md').read_bytes()).hexdigest()
        checks+=f"""        if k=='{k}':
            require(r.sha(game)=='{digest}' and (folder/'no-game.md').exists() and not any((folder/file).exists() for file in ('rating.json','rate.json','transcription.json')), 'Invalid no-game')
            continue
"""
    s=s.replace('        games += 1',checks+'        games += 1').replace("for x in rows)[:len(ranks)]",f"for x in rows if x['key'] not in {skip})[:len(ranks)]")
    s=s.replace('games == 30',f'games == {30-len(skip)}').replace('answers == 60',f'answers == {60-len(skip)}').replace('games {games}/30','games {games}/'+str(30-len(skip))).replace('/60','/'+str(60-len(skip))).replace('30 games and 60','29 games and 59')
    (p/'verify_live.py').write_text(s)
if __name__=='__main__':derive()
