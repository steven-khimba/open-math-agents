# Finite audit of board claim 1290793

The public board note does not state the range of `s`. This audit tests
the following restricted interpretation:

> If `x` is odd, `s>=1`, and every odd prime divisor of
> `x^(2^s)+1` has odd multiplicative order for `-2`, then
> `x=1` or `x` is congruent to `1` or `-1` modulo 16.

The companion script
[`erdos1052-kummer-odd-order-audit.py`](erdos1052-kummer-odd-order-audit.py)
is an exact **finite counterexample search**, not a proof.  It completely
factors each tested integer with SymPy `factorint`, checks the product of
the returned factors, and certifies every returned factor above 64 bits
with PARI/GP `isprime`.  SymPy's primality test is deterministic through
64 bits.  For a certified odd prime `p`, if `u` is the odd part of `p-1`,
then `ord_p(-2)` is odd exactly when `(-2)^u=1 mod p`.  The script uses
this exact modular-power criterion and does not need to factor `p-1`.

PARI/GP is therefore required when a run returns factors above 64 bits.
The recorded default run checked 40,573 distinct returned prime factors;
the largest had 131 bits, and PARI/GP rigorously certified all 181 factors
above 64 bits.

Run from the repository root:

```text
python3 research/erdos1052/erdos1052-kummer-odd-order-audit.py
```

The default audit recorded on 5 December 2026 tested every odd
bad-residue candidate in the following exclusive ranges:

| `s` | `x` limit | candidates tested | counterexamples |
|---:|---:|---:|---:|
| 1 | 20,000 | 7,500 | 0 |
| 2 | 5,000 | 1,875 | 0 |
| 3 | 1,500 | 563 | 0 |
| 4 | 300 | 113 | 0 |

An additional scan of every odd `x<100,000` at `s=1` found 192 values
satisfying the prime-support hypothesis.  Their residues modulo 16 were
98 occurrences of 1 and 94 occurrences of 15, with no other residue.

The lower bound `s>=1` is essential.  At `s=0` there are immediate exact
counterexamples:

```text
x=5:  x+1=2*3,  ord_3(-2)=1
x=21: x+1=2*11, ord_11(-2)=5
```

Neither 5 nor 21 is congruent to `1` or `-1` modulo 16.  Thus any version
of the board claim allowing `s=0` is false.  The finite tests above found
no counterexample to the explicitly scoped `s>=1` claim, but do not
establish it; a complete Kummer or reciprocity proof is still required
before it can be used as a theorem.
