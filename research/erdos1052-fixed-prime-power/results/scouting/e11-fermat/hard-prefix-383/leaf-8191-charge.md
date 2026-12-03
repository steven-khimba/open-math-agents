# Eighth-leaf continuation after seventh leaf 8191

For the first-seven labels \(11,19,23,31,127,383,8191\), the
[59-bit projection](projection-8191-59.out) gives 18 possibilities
for the eighth label. The [direct eighth-leaf ledger](eight-8191-315k.out)
excludes 12. Among the remaining six labels, an
[exact charge split](leaf-8191-charge.out) tests all 21 possible
allocations of the unspent charge to optional later leaves.

The [zero-charge partition for 524287](leaf-8191-shards-524287-0.out)
and the [one-charge partition for 131071](leaf-8191-shards-131071-1.out)
exclude two more allocations. The last allocation, eighth label
131071 and zero optional leaf charge, also closes in all twelve
[depth-15 shards](leaf-8191-shards-131071-0.out). This excludes
the entire first-seven sequence.

The direct charge split uses `eight-tight` at bit 117, with the
desired `E11_OPTIONAL_LEAF_CHARGE` and arguments
`e11-fermat 117 2300000 0 1 0 23 31 127 383 8191 p8`.
The three depth-15 partitions use
`e11-fermat 117 8000000 15 12 shard 23 31 127 383 8191 p8`.
Run the [combined audit](../leaf-prefix-residual-audit.py) from its
directory to check how these exclusions change the residual cases.
