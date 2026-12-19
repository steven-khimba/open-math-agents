"""Small positive controls and completion checks for the two-entry replay."""
from pathlib import Path
from two_groups import F, Counter, choices, finish
if not __debug__: raise RuntimeError('Assertions required')
# A 5² group directly supplies 13.
assert finish(5,13,F(26,25),(),1,13,0,1,0,{5,13},Counter())
# Synthetic residual testing odd powers when one self-return was already counted.
assert finish(3,7,F(28,27),(),2,7,0,1,1,{3,7},Counter())
# Supplying the ordinary root 3 consumes it and makes 5 a new root.
assert list(choices(7,11,(3,),3,5,0,1,0,{7,11}))==[(5,(5,),0,0,0,1)]
for name,expected in [('two_short_all.log',2),('two_long_all.log',1)]:
    lines=Path(__file__).with_name(name).read_text().splitlines()
    assert not any('match' in line for line in lines)
    assert lines[-1].startswith('complete')
    assert sum(line.startswith('complete') for line in lines)==expected
print('Three controls passed. Three completed searches, zero matches.')
