"""Audit all raw prefixes against the path-cover solver, with optional gap filling."""
import argparse
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path

from h2_3e19_charge_replay import native_input, run_checkpointed
from h2_3e19_phase2_reverse_prefix import reverse_prefixes
from h2_3e19_phase2_small_children import CUTOFF, MIN_INDEX, PHASE_TWO_ABUNDANCE


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory',type=Path)
    parser.add_argument('--fill',action='store_true',help='replay missing raw prefixes without supply cutoffs')
    parser.add_argument('--manifest',type=Path,help='write counts and input digests in reverse enumeration order')
    parser.add_argument('--jobs',type=int,default=1)
    parser.add_argument('--without-supply-only',action='store_true')
    parser.add_argument('--exclude-active',action='store_true',
                        help='during fill, skip the screened set being handled by the active cover run')
    parser.add_argument('--recheck-earlier',action='store_true',
                        help='during fill, select screened prefixes already checked by the older binaries')
    parser.add_argument('--recheck-supply',action='store_true',
                        help='prioritise costly completed runs that used supply bounds')
    args=parser.parse_args()
    base=args.directory
    binary=base/'native-cover3'
    digest=sha256(binary.read_bytes()).digest()
    upper=PHASE_TWO_ABUNDANCE
    lower=upper/(1+Fraction(1,1<<(4*MIN_INDEX)))
    raw=reverse_prefixes()
    assert len(set(raw))==len(raw)==11632
    common=((1<<72)-1,(1<<170)-1,lower,0,True,12)
    full=(*common,[(1<<38,6),(1<<50,7),(1<<64,8),(1<<96,9)],upper)
    bare=(*common,[],upper)
    matched=set()
    records={}

    def audit(directory,params,select_only=False):
        successes={}
        for file in directory.glob('*.json'):
            lo,hi,key=file.stem.split('-')
            assert int(hi)==int(lo)+1
            counts=json.loads(file.read_text())
            if (isinstance(counts,list) and len(counts)==3 and
                    all(type(x) is int and x>=0 for x in counts) and
                    counts[0]>0 and counts[1:]==[0,0]):
                successes[key]=counts[0]
        selected=[]
        before=len(matched)
        total=0
        for state in raw:
            if state in matched:
                continue
            key=sha256(digest+native_input([state],*params).encode()).hexdigest()
            if key in successes:
                selected.append((successes[key],state))
                if not select_only:
                    matched.add(state)
                    records[state]={'supply':bool(params[-2]),'visits':successes[key],'digest':key}
                total+=successes[key]
        if select_only:
            return [s for _,s in sorted(selected,key=lambda x:x[0],reverse=True)]
        print(directory.name,len(matched)-before,'additional raw prefixes,',total,'visits',flush=True)

    direct=base/'checkpoint-raw-direct'
    audit(direct,bare)
    if not args.without_supply_only:
        audit(base/'checkpoint-cover3',full)
    missing=[s for s in raw if s not in matched]
    print(len(matched),'of',len(raw),'raw prefixes matched,',len(missing),'unverified.',flush=True)
    if args.fill and missing:
        if args.recheck_supply:
            assert args.without_supply_only
            missing=audit(base/'checkpoint-cover3',full,select_only=True)
        if args.recheck_earlier:
            from h2_3e19_charge_replay import prefix_states
            from h2_3e19_phase2_joint_prefixes import passes_joint_tail
            from h2_3e19_phase2_unrestricted import proved_prefixes
            original=list(prefix_states(CUTOFF,12,lower,upper,terminal_is_seed=True))
            assert set(original)==set(raw)
            joint=[s for s in original if passes_joint_tail(s,CUTOFF,lower)]
            screened=[s for s in joint if passes_joint_tail(s,CUTOFF,lower,True,True)]
            first=sha256((base/'native-inclusive-window').read_bytes()).digest()
            second=sha256((base/'native-mersenne-capture').read_bytes()).digest()
            old=set(proved_prefixes(original,base/'checkpoint-phase2-inclusive-1412',full,first))
            old.update(proved_prefixes(joint,base/'checkpoint-phase2-inclusive-joint',full,first))
            previous=[s for s in screened if s not in old]
            old.update(proved_prefixes(previous,base/'checkpoint-phase2-screened-unrestricted',
                                       full,second,chunk_size=25))
            selected=old.intersection(screened).intersection(missing)
            missing=[s for s in screened if s in selected]
        if args.exclude_active:
            from h2_3e19_phase2_joint_prefixes import passes_joint_tail
            # This selection only schedules work. It cannot certify any state.
            missing=[s for s in missing if not (passes_joint_tail(s,CUTOFF,lower)
                     and passes_joint_tail(s,CUTOFF,lower,True,True))]
        print(len(missing),'prefixes scheduled for direct replay.',flush=True)
        run_checkpointed(binary,missing,0,len(missing),bare,direct,1,args.jobs)
        audit(direct,bare)
    if args.manifest:
        report={'binary_sha256':digest.hex(),'prefixes':len(raw),'covered':len(matched),
                'visits':sum(r['visits'] for r in records.values()),
                'results':[records.get(s) for s in raw]}
        args.manifest.write_text(json.dumps(report,separators=(',',':'))+'\n')
        for s in raw:
            if s not in records:
                print('Unverified',sorted(s[0]),s[1],str(s[2]))
    if len(matched)!=len(raw):
        raise SystemExit(1)


if __name__=='__main__':
    main()
