#!/usr/bin/env bash
# Exact replay, reusing the independently certified four-/five-leaf cap-eight gaps.
set -euo pipefail

cd "$(dirname "$0")"
work=${1:?supply an existing work directory}
solver=${2:?supply the absolute path to the compiled seven-leaf continuation}
envelope="$work/envelope.out"
helper=check_fermat_e13_seven_retained_ranks.py

python3 check_fermat_e13_seven_leaf_envelope.py 82 4 3000000000000000000 > "$envelope"
python3 "$helper" four-tuples "$envelope" > "$work/four-tuples.out"
python3 check_fermat_e13_four_frontier.py 10000 20 enumerate "$work/four-tuples.out" projection > "$work/four.frontier"

gaps() {
    local rank=$1 shape=$2 cutoff=$3 rows=$4 cap=2
    shift 4
    local k
    for k in "$@"; do
        if [[ "$k" != inherited ]]; then
            "$solver" "$work/$rank-$shape.frontier" "$cutoff" "$k" 0 "$rows" 4611686018427387903 "$cap"                 > "$work/$rank-$shape-cap$cap-bit$k.out"
            tail -n 1 "$work/$rank-$shape-cap$cap-bit$k.out"
        fi
        cap=$((cap + 1))
    done
}

for shape in A C; do
    python3 "$helper" starter "$shape" > "$work/three-$shape.frontier"
    python3 "$helper" split-four "$work/four.frontier" "$shape" > "$work/four-$shape.frontier"
    python3 "$helper" "five-$shape" "$envelope" > "$work/five-$shape-tuples.out"
    python3 check_fermat_e13_five_frontier.py 4000 30 "$work/five-$shape-tuples.out" 13 projection         > "$work/five-$shape.frontier"
done
gaps three A 10000000000000 1 10 16 19 22 22 27 28
gaps three C 10000000000000 1 11 16 23 23 29 29 32
gaps four A 100000000000000 5299 20 20 28 30 34 40 46
gaps four C 100000000000000 2900 20 24 28 36 40 42 inherited
gaps five A 1000000000000000 11932 30 30 36 40 44 50 inherited
gaps five C 1120000000000000000 7752 30 36 40 48 52 52 inherited

for cap in 7 8; do
    python3 "$helper" "charge$cap" "$envelope" > "$work/charge$cap-tuples.out"
    python3 check_fermat_e13_seven_interval_frontier.py 4000 82 "$work/charge$cap-tuples.out" "internal=$((8-cap))"         > "$work/charge$cap.frontier"
    rows=$(awk '/^prefix checkpoints/{print $3; exit}' "$work/charge$cap.frontier")
    "$solver" "$work/charge$cap.frontier" 3000000000000000000 82 0 "$rows" > "$work/charge$cap.out"
    tail -n 1 "$work/charge$cap.out"
done
python3 "$helper" remaining "$envelope" > "$work/remaining-tuples.out"
