"""Exercise a reference ruling outside the Skill, not generated game behaviour."""
from collections import Counter
from itertools import product


def majority(votes, fallback):
    winners = [v for v, count in Counter(votes).items() if v and count * 2 > len(votes)]
    if len(winners) > 1:
        raise ValueError(votes)
    return winners[0] if winners else fallback


for seats in (4, 5, 6):
    count = 0
    for votes in product(('A', 'B', 'C', None), repeat=seats):
        outcome = majority(votes, 'hold')
        finding = majority(votes, 'unresolved')
        # A is correct. B and C are distinct wrong accounts. None is blank.
        verdicts = [vote == 'A' for vote in votes]
        if len(verdicts) != seats or (finding == 'A') != (sum(verdicts) > seats/2):
            raise ValueError(votes)
        if max(votes.count(x) for x in 'ABC') <= seats/2:
            if (outcome, finding) != ('hold', 'unresolved'):
                raise ValueError(votes)
        elif outcome != finding or votes.count(outcome) <= seats/2:
            raise ValueError(votes)
        count += 1
    print(seats, count, 'profiles passed')
