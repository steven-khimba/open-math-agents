"""Match completed phase-two inputs to the full screened set, irrespective of run order."""
import argparse
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path

from h2_3e19_charge_replay import native_input, prefix_states
from h2_3e19_phase2_joint_prefixes import passes_joint_tail
from h2_3e19_phase2_small_children import CUTOFF, MIN_INDEX, PHASE_TWO_ABUNDANCE


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory',type=Path)
    parser.add_argument('--missing',type=Path)
    args = parser.parse_args()
    base = args.directory
    upper = PHASE_TWO_ABUNDANCE
    lower = upper / (1 + Fraction(1,1 << (4*MIN_INDEX)))
    bounds = [(1<<38,6),(1<<50,7),(1<<64,8),(1<<96,9)]
    params = ((1<<72)-1,(1<<170)-1,lower,0,True,12,bounds,upper)
    raw = list(prefix_states(CUTOFF,12,lower,upper,terminal_is_seed=True))
    joint = [s for s in raw if passes_joint_tail(s,CUTOFF,lower)]
    screened = [s for s in joint if passes_joint_tail(s,CUTOFF,lower,True,True)]
    assert len(raw)==11632 and len(screened)==len(set(screened))==2264
    needed = set(screened)
    matched = set()

    def audit(binary, directory, source, chunk):
        digest = sha256((base/binary).read_bytes()).digest()
        # The same request may have had a different position in an earlier run.
        by_hash = {}
        for file in (base/directory).glob('*.json'):
            lo,hi,key = file.stem.split('-')
            counts = json.loads(file.read_text())
            if (isinstance(counts,list) and len(counts)==3 and
                    all(type(x) is int and x>=0 for x in counts) and
                    counts[0]>=int(hi)-int(lo) and counts[1]==0):
                by_hash[key]=int(hi)-int(lo)
        old = len(matched)
        for i in range(0,len(source),chunk):
            block = source[i:i+chunk]
            key = sha256(digest+native_input(block,*params).encode()).hexdigest()
            if by_hash.get(key)==len(block):
                matched.update(s for s in block if s in needed)
        print(directory, len(matched)-old, 'additional screened prefixes')

    audit('native-inclusive-window','checkpoint-phase2-inclusive-1412',raw,100)
    audit('native-inclusive-window','checkpoint-phase2-inclusive-joint',joint,100)
    previous = [s for s in screened if s not in matched]
    audit('native-mersenne-capture','checkpoint-phase2-screened-unrestricted',previous,25)
    audit('native-cover3','checkpoint-cover3',screened,1)
    missing = [i for i,s in enumerate(screened) if s not in matched]
    print(f'{len(matched)} of {len(screened)} covered, {len(missing)} still unverified.')
    if args.missing:
        args.missing.write_text(json.dumps(missing)+'\n')
    if missing:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
