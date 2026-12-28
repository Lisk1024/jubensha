"""Check frozen inputs and bounded examples without calling a model."""
from hashlib import sha256
import re
from variants import ARMS, BASE, HERE, NEW, OLD, PATHS, bundle, component

def check_hashes(manifest):
    for line in manifest.read_text().splitlines():
        digest, path = line.split('  ')
        assert sha256((manifest.parent/path).read_bytes()).hexdigest() == digest, path


def controls():
    # Each source quote anchors a manual finding. The following toy alternatives
    # exercise the worksheet's assumptions, not a parser for generated stories.
    def source(code, line, phrase):
        game = HERE.parent/'pilot06'/code/'output.md'
        assert phrase in game.read_text().splitlines()[line-1], (code, line)
    source('2763', 6, 'eve of the annual student exhibition')
    source('2763', 40, 'Arthur swings plaster Double')
    source('2763', 113, 'you assumed was Leo’s piece falling')
    source('2764', 213, 'Arthur handed Beatrice a wrapped object')
    source('2764', 217, 'Heard slam')
    source('3563', 69, 'too small for a person to pass through')
    source('3563', 97, 'exits through ventilation panel')
    source('3563', 390, 'six-inch gap')
    source('3564', 74, 'corridor mouth')
    source('3564', 77, 'Two weeks after incident')
    source('3564', 486, 'Could not make out a person')
    source('3564', 570, 'six weeks later')

    def distinguish(predictions, guaranteed, extra):
        # Predictions of literal observations under the competing accounts.
        # A missing prediction cannot disprove an account.
        def survivors(cards):
            return {name for name, facts in predictions.items()
                    if all(key not in facts or facts[key] == value
                           for key, value in cards.items())}
        full = {**guaranteed, **extra}
        assert survivors(full) == {'intended'}
        for clue in extra:
            reduced = full.copy()
            del reduced[clue]
            assert len(survivors(reduced)) > 1
            assert survivors({**reduced, clue:full[clue]}) == {'intended'}

    distinguish({'intended':dict(crack=True, observed_sleeve='blue'),
                 'staged':dict(crack=True, observed_sleeve='red')},
                dict(crack=True), dict(observed_sleeve='blue'))
    distinguish({'intended':dict(transfer=True, intact=True),
                 'earlier':dict(transfer=True, intact=False)},
                dict(transfer=True), dict(intact=True))
    distinguish({'intended':dict(oil=True, flame_applied_after_spill=True),
                 'accident':dict(oil=True, flame_applied_after_spill=False)},
                dict(oil=True), dict(flame_applied_after_spill=True))
    distinguish({'intended':dict(glow=True, operator='Felix', flow_before_turn=True),
                 'other student':dict(glow=True, operator='other'),
                 'already stopped':dict(glow=True, flow_before_turn=False)},
                dict(glow=True), dict(operator='Felix', flow_before_turn=True))

    def feasible(seconds, passable):
        return passable and 30 / 1 + 10 <= seconds
    assert not feasible(40, False) and not feasible(39, True) and feasible(40, True)
    def consistent(values):
        return len(set(values)) == 1
    assert not consistent([2, 6, 6]) and consistent([6, 6, 6])
    assert not consistent(['mouth','midpoint']) and consistent(['midpoint']*2)
    assert not consistent(['actor','bystander']) and consistent(['actor']*2)


def verify():
    check_hashes(BASE/'S1.sha256')
    check_hashes(HERE/'S7.sha256')
    assert len(PATHS) == len(set(PATHS)) == 7
    assert {str(f.relative_to(NEW)) for f in NEW.rglob('*') if f.is_file()} == set(PATHS)
    assert bundle('S1') == (BASE/'bundle.md').read_bytes()
    assert bundle('S7') == (HERE/'bundle.md').read_bytes()
    for path in PATHS:
        assert component(path,'S7') == (NEW/path).read_bytes()
    assert len({bundle(a) for a in ARMS}) == len(ARMS)
    before, after = [(root/'SKILL.md').read_text() for root in (OLD, NEW)]
    assert before.split('## 2.')[0] == after.split('## 2.')[0]
    assert before.split('## 3.')[1] == after.split('## 3.')[1]
    assert re.findall(r'^\d+\. `(.+?\.md)`', after, re.M) == PATHS[1:]
    assert len(bundle('S7')) <= len(bundle('S1'))
    assert len(bundle('S7').split()) <= len(bundle('S1').split())
    import sys
    sys.path.insert(0,str(HERE.parents[1]/'portability'))
    import replay
    packets = replay.packets()
    for arm in ARMS:
        for case,(original,_) in packets.items():
            assert original.count(bundle('S1')) == 1
            test = original.replace(bundle('S1'), bundle(arm))
            assert test.replace(bundle(arm),bundle('S1')) == original
            assert test.endswith((HERE.parent/'pilot06' / ('271'+case[-1])/'input.md').read_bytes())
        print(arm, len(bundle(arm)), len(bundle(arm).decode().split()), sha256(bundle(arm)).hexdigest()[:12])
    controls()
    print('PASS: 7 files, contract, A–E, 8 variants x 2 packets, 4 source cases and synthetic contrasts')


if __name__ == '__main__':
    verify()
