"""Generate equality checks against the exact upstream types, for the LTS pin."""
import re
from pathlib import Path
src=Path('Consequences.lean').read_text()
a=Path('AllFive.lean').read_text()
types=dict(re.findall(r'^theorem (\w+) : (.+?) :=',a,re.M))
orig=Path('../FiveConsequences.lean').read_text()
targets=dict(re.findall(r'theorem (\w+) \(abcBound : .*?\) :\n    type_of% @(\S+)',orig))
targets['abcBound']='ABC.abc.variants.lt_constant_mul'
assert types.keys()==targets.keys() and len(types)==6
defs=src[src.index('namespace Hall'):src.index('-- Source:')]
output=orig[:orig.index('/-!')]+'\nopen Filter\nnamespace StandaloneCheck\n'+defs
for name,target in targets.items():
    output+=f'theorem {name} : ({types[name]}) = (type_of% @{target}) := rfl\n#print axioms {name}\n'
Path('Compare.lean').write_text(output+'end StandaloneCheck\n')
