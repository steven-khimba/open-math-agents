"""Check the Lean axiom reports in a saved or freshly replayed package."""
from pathlib import Path
import re, sys

base=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent
standard={'propext','Classical.choice','Quot.sound'}
def require(module, theorem, native=()):
    log=(base/f'{module}.log').read_text()
    if 'sorryAx' in log or 'error:' in log or 'error(' in log:
        raise SystemExit(f'{module}: failed compilation or placeholder')
    matches=re.findall(r"'"+re.escape(theorem)+r"' depends on axioms:\s*\[([^\]]*)\]",log)
    if len(matches)!=1:raise SystemExit(f'{theorem}: missing or duplicate report')
    deps={v.strip() for v in matches[0].split(',')}
    remaining=deps-standard
    for name in native:
        matched={v for v in remaining if re.fullmatch(r'(?:Erdos939\.)?'+re.escape(name)+r'\._native\.native_decide\.ax_[0-9_]+',v)}
        if len(matched)!=1:raise SystemExit(f'{theorem}: expected native declaration for {name}, saw {deps}')
        remaining-=matched
    if remaining:raise SystemExit(f'{theorem}: unexpected dependencies {remaining}')
    print(f'{theorem}: standard axioms and {len(native)} native decisions')
require('BealHeight','Erdos939.heightBounds')
require('FullEnumeration','Erdos939.FullEnumeration.fourFull_mem_candidates')
require('FastSound','Erdos939.FastSound.no_oddPairWitness_of_run')
require('ParallelPairs','Erdos939.FastPairs.run_of_parallel')
for theorem in ['four_empty','erdos_939_negative']:
    require('Negative939','Erdos939.'+theorem,['FastPairs.verified'])
if (base/'Graph112.log').exists() or (base/'Graph112.lean').exists():
    require('Graph112','Erdos939.witnessPrimes')
    require('Graph112','Erdos939.fifthPrimes')
    require('Graph112','Erdos939.residual_lower_bound')
    for theorem in ['low_successor','low_layer','graph_row','graph_eight','graph_binary']:
        require('Graph112','Erdos939.'+theorem,
            ['boundedSuccessors','checkSmall','Fifth.smallPrime','Fifth.verified'])
