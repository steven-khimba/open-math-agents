"""Check every early freeze of a unit-ending arm at odd seed three."""

from functools import cache
from pathlib import Path
from runpy import run_path


TRIPLE = run_path(str(Path(__file__).with_name('erdos1052-three-root-uniform.py')))
PRIMES = TRIPLE['PRIMES']
PERIOD = TRIPLE['PERIOD']
preceding = TRIPLE['preceding']


def remove_minus_ones(masks):
    return tuple(mask & ~(1 << (prime-1))
                 for prime, mask in zip(PRIMES, masks, strict=True))


@cache
def check_predecessors(shift, masks):
    clean = remove_minus_ones(masks)
    if clean != masks:
        assert TRIPLE['direct_search'](15*shift, 2, 2, 96) == 0
    return clean


def verify():
    if not __debug__:
        raise RuntimeError('Run without Python optimization.')
    # A growing root ending with a unit step cannot have a fixed
    # prime predecessor, so its root mask excludes minus one.
    initial = remove_minus_ones(tuple((1 << prime) - 2 for prime in PRIMES))
    masks = preceding(initial, 1)
    assert masks is not None
    states = {(1, check_predecessors(3, masks), 3)}
    checked_words = set()
    for bit_index in range(2, 22):
        extended = set()
        for age, mask, shift in states:
            extended.add(((age + 1) % PERIOD, mask, shift))
            parent = preceding(mask, age)
            if parent is None:
                continue
            word = shift | (1 << bit_index)
            clean = check_predecessors(word, parent)
            if clean != parent:
                checked_words.add(word)
            if all(clean):
                extended.add((1, clean, word))
        states = extended
    assert len(checked_words) == 3293
    assert len(states) == 1167
    print('All 3,293 possible new freezes through 22 bits excluded.')


if __name__ == '__main__':
    verify()
