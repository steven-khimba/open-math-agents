# Earliest possible event in the pure-chain sweep

After forced no-mark updates, a ray at integer mantissa prefix \(v\)
has next possible marked prime \(2v+1\). The optional
earliest-event schedule compares that label with the smallest pending
optional start. Each decision still retains both admissible outcomes.
The event order changes the work needed for separation and preserves
the set of possible gains.

At charge six, the schedule closed the \(J=-9\) and \(J=-2\) lanes.
The independent target-skip rule is also used for \(J=-2\). The rule
discards any next prime whose gain by itself would exceed what remains
above the minimum gain at the current prefix. Both lanes use the
same prefix interval and definite combinatorial bounds as the
[interleaved sweep](pure-chain-interleaved-gains.md).

From the repository root, replay with

~~~sh
python3 results/cyclotomic/check_interleaved_pure_chain_gain.py \
  --compress-starts --earliest-event --charge 6 --bits 95 \
  --max-precision 95 --max-steps 50000000 --exponents -9
python3 results/cyclotomic/check_interleaved_pure_chain_gain.py \
  --compress-starts --earliest-event --target-skips --charge 6 --bits 95 \
  --max-precision 95 --max-steps 65000000 --exponents -2
~~~

The [\(J=-9\) replay](pure-chain-earliest-event-charge-six-minus9.out)
gives radius \(2^{-1331}\). The
[\(J=-2\) replay](pure-chain-earliest-event-charge-six-minus2.out)
gives radius \(2^{-1415}\).

## Charge-seven lanes

The [initial charge-seven replay](pure-chain-earliest-event-charge-seven-low.out)
excludes all 11 listed targets with common radius \(2^{-1244}\).
Its command is

~~~sh
python3 results/cyclotomic/check_interleaved_pure_chain_gain.py \
  --compress-starts --earliest-event --target-skips \
  --charge 7 --bits 95 --max-precision 95 --max-steps 65000000 \
  --exponents 12 -17 -5 7 19 -10 2 14 -15 -3 9
~~~

The [second charge-seven replay](pure-chain-earliest-event-charge-seven-mid.out)
excludes ten more targets in \(94{,}656{,}187\) nodes, with common radius
\(2^{-1464}\). Run the same command with
~~~sh
--exponents -8 4 16 -13 -1 11 -18 -6 6 18
~~~

The [third charge-seven replay](pure-chain-earliest-event-charge-seven-midhigh.out)
excludes six further targets with common radius \(2^{-1489}\).
Run the same command with `--max-steps 85000000 --exponents 1 -11 13 -16 -4 8`.
