# Aggregate certified cyclotomic frontier

Two independent post-representative certificates now eliminate records from
the same 189-component baseline:

- the prime-cofactor sieve eliminates four records; and
- the bounded tranche12 factor certificate eliminates six records.

Their intersection is exactly the single record `(25391,32,32)`.  The union
therefore contains nine, not ten, records.  Recomputing the frontier by record
identity gives:

- **180** unresolved cyclotomic components;
- **58** unresolved components at most 512 bits;
- at most **110,507** candidate prime-power rows; and
- at most **360** exponent-one prime rows.

[`erdos1052-a55-cyclotomic-union-replay.py`](erdos1052-a55-cyclotomic-union-replay.py)
hash-pins and executes both component proof replays, reconstructs the common
189-record baseline, proves the exact one-key intersection and nine-key union,
and recomputes all four frontier statistics from the surviving records.  It
does not rerun factorisation: the tranche replay validates only its pinned
case outputs.  The aggregate replay also snapshots the saved branch bundle
before and after its own reconstruction.

This is a strict improvement for the closest saved parent, not a closure of
the remaining 180 records, the full parent continuation, or Erdős 1052.
