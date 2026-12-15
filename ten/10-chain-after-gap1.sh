#!/bin/zsh
# Wait for gap 1, then close gap 2 and run an all-prefix digest-validation.
set -euo pipefail

cd /Users/stevenkearney/dev/lefttosolve-work/erdos1052-research
gap1_log="ten/10-full-resume-gap1.log"
gap2_log="ten/10-full-resume-gap2.log"
aggregate_log="ten/10-aggregate-replay.log"
coverage_log="ten/10-coverage.log"
checkpoint_dir=".cache_hargrave/h2-charge/deep-cap13"
gap1_driver_pid="36789"

# The detached-screen listing can be transient while its pty starts.  The
# driver PID is recorded at launch and is the reliable liveness gate here.
while kill -0 "$gap1_driver_pid" 2>/dev/null; do
  sleep 30
done

if ! grep -Eq '^Horizon [0-9]+: [0-9]+ visits, 0 unresolved\.$' "$gap1_log"; then
  print 'gap 1 did not finish with zero unresolved cases; chain stopped.' >> ten/10-chain.log
  exit 1
fi

print 'gap 1 verified; starting gap 2 [65425,82478).' >> ten/10-chain.log
/usr/bin/time -p python3 -Bu experiments/h2_3e19_charge_replay.py \
  --native .cache_hargrave/h2-charge/deep-full --native-jobs 4 \
  --cap 13 --minimum-a 257 \
  --charge-cutoff 26959946667150639794667015087019630673637144422540572481103610249216 \
  --horizon 4835703278458516698824703 --known-supply \
  --prefix-range 65425 82478 --checkpoint-dir "$checkpoint_dir" --chunk-size 25 \
  > "$gap2_log" 2>&1

if ! grep -Eq '^Horizon [0-9]+: [0-9]+ visits, 0 unresolved\.$' "$gap2_log"; then
  print 'gap 2 did not finish with zero unresolved cases; aggregate stopped.' >> ten/10-chain.log
  exit 1
fi

print 'gap 2 verified; starting all-prefix aggregate replay.' >> ten/10-chain.log
/usr/bin/time -p python3 -Bu experiments/h2_3e19_charge_replay.py \
  --native .cache_hargrave/h2-charge/deep-full --native-jobs 4 \
  --cap 13 --minimum-a 257 \
  --charge-cutoff 26959946667150639794667015087019630673637144422540572481103610249216 \
  --horizon 4835703278458516698824703 --known-supply \
  --checkpoint-dir "$checkpoint_dir" --chunk-size 25 > "$aggregate_log" 2>&1

zsh ten/10-coverage.sh "$checkpoint_dir" 82478 > "$coverage_log"
print 'all intervals covered and aggregate replay completed.' >> ten/10-chain.log
