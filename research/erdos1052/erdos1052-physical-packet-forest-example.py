from fractions import Fraction
from itertools import product
from math import gcd, prod

vertices = (1, 2, 3)
exterior = (4, 0, 0)
# Each distinct physical row contributes its own choice, even for the same pair.
packets = ((1, 2, 10), (1, 2, 2), (2, 1, 9), (2, 1, 3),
           (2, 3, 10), (2, 3, 2), (3, 2, 4))

aggregates = {(p, q): sum(v for src, dst, v in packets if (src, dst) == (p, q))
              for p in vertices for q in vertices}
scales = tuple(gcd(exterior[q - 1], *(aggregates[p, q] for p in vertices))
               for q in vertices)
choices = []
for q, incoming, scale in zip(vertices, exterior, scales):
    options = [(p, Fraction(v, scale)) for p, dst, v in packets if dst == q]
    if incoming:
        options.append((0, Fraction(incoming, scale)))
    choices.append(options)


def rooted(choice):
    parents = {q: p for q, (p, _) in zip(vertices, choice)}
    for q in vertices:
        seen = set()
        while q:
            if q in seen:
                return False
            seen.add(q)
            q = parents[q]
    return True


forests = [choice for choice in product(*choices) if rooted(choice)]
weights = [prod(weight for _, weight in choice) for choice in forests]
print('column scales:', scales)
print('all choices:', prod(map(len, choices)))
print('rooted forests:', len(forests))
print('primitive determinant:', sum(weights))
print('maximum forest weight:', max(weights))
print('maximum heavy count at threshold 2:',
      max(sum(weight >= 2 for _, weight in choice) for choice in forests))
assert scales == (4, 4, 12)
assert prod(map(len, choices)) == 18
assert len(forests) == 4
assert sum(weights) == 3
assert max(weights) == Fraction(25, 12)
assert max(sum(weight >= 2 for _, weight in choice) for choice in forests) == 1
