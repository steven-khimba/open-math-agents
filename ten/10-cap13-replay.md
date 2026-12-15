# Experiment 10 — cap-13 replay for the fixed \(3^{19}\) core

## Purpose

Attempt the complete finite replay that would certify the cap-13 branch
through \(2^{224}\).  This is a computational sub-lemma only: a successful
zero-unresolved output must still be combined with the independently stated
reduction from #1052 to this fixed-core branch.

## Exact replay identity

* Driver: `experiments/h2_3e19_charge_replay.py`
  (`e8a7f0016b729cb5692855439a897fccef580cbeedf420e41b25dcfa7d6fcce5`)
* Native executable: `.cache_hargrave/h2-charge/deep-full`
  (`a513732699e974e1bc124801ab4c4953253c65a1840860a22eb58e658768c273`)
* Parameters: cap 13, `minimum-a=257`, charge cutoff `2^224`, successor
  horizon `2^82-1`, known supply bounds, and chunks of 25 prefixes.

The old `deep-cap13` checkpoints bind exactly this executable and request.
Before this experiment they covered 11,350 of 82,478 prefixes, namely
`[0,5925)` and `[60000,65425)`, with zero unresolved cases.  They are reused,
not repeated.  The only outstanding intervals are `[5925,60000)` and
`[65425,82478)`.

## Reproduction / resumption

Run each missing interval (or omit `--prefix-range` once the matching
checkpoint directory is retained):

```sh
python3 -Bu experiments/h2_3e19_charge_replay.py \
  --native .cache_hargrave/h2-charge/deep-full --native-jobs 4 \
  --cap 13 --minimum-a 257 \
  --charge-cutoff 26959946667150639794667015087019630673637144422540572481103610249216 \
  --horizon 4835703278458516698824703 --known-supply \
  --prefix-range 5925 60000 \
  --checkpoint-dir .cache_hargrave/h2-charge/deep-cap13 --chunk-size 25
```

The run log is `ten/10-full-resume-gap1.log`.  A fresh independent check of
chunk `[0,25)` is stored in `ten/10-checkpoint-cap13/` and logged in
`ten/10-sample-0-25.log`: it closed 1,126,544 visits with zero unresolved in
29.01 seconds.

## Current status

The first missing interval is running in detached `screen` session
`h2cap13gap1`; it uses four native workers. A second detached session,
`h2cap13chain`, waits for its verified completion, runs the second gap, then
runs an all-prefix aggregate replay. The latter rechecks every checkpoint
against the executable and exact request hash. `ten/10-coverage.sh` is the
separate structural interval-coverage checker. Checkpoint chunks are atomic
and every command is safe to resume after interruption. Do not report a
cap-13 certificate until both gaps are closed and the aggregate replay prints
zero unresolved cases.

## Cross-checks during the run

* `zsh ten/10_rebuild.sh` regenerated the native source in a separate directory and obtained a byte-identical executable. The [four reverse controls](10_rebuild.log) independently reproduced the supply thresholds at 38, 50, 64 and 96 bits with no unresolved cases. These are the four prior bounds used by the running search.
* `python3 -B ten/10_crosscheck.py` compared the ascending prime search with a reconstruction by disjoint whole endpoint trees using trial division. [All 82,478 states matched](10_crosscheck.log), including the exact abundance and remaining charge. The program writes a manifest of 3,300 expected native request keys to the local cache.
* `python3 -B ten/10_monitor.py` checks the manifest hash and executable, reads only matching completed chunks, counts visits and unresolved cases, and lists live worker CPU times. Checkpoint keys bind inputs, not the contents of the returned counts. The fresh sample in the runbook checks one chunk independently.
* The command-line horizon is a field in the request hash. The generated full-cover backend reads it, then computes its own per-state bound H = 4 times the maximum next-row bound. It includes an allowance above H and reports an open state if H exceeds 512 bits. The replay does not simply truncate all rows at 82 bits.
