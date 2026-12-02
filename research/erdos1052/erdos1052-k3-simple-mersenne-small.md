# Exact small-a screen: the B=0 simple-third-row Mersenne branch

This note uses only the local hypotheses already supplied by the surrounding
reductions:

\[
p=2^d-1,\quad q=(p^e+1)/(p+1),\quad
q+1=2^c r,\quad r+1=2^z p^v,
\]

where `p,q,r` are distinct odd primes, `e>=3` is prime, `c,z>=1`, and the
binary transfer is `D=p^(e-v)<=8193` (the `a<=13` consequence).

## Classification

The Mersenne possibilities are `p=3,7,31,127,8191`.

For `p>3` and `v>0`, the local equations give `q=1 (mod p)`, `r=-1 (mod p)`,
and then `2^(c-1)=-1 (mod p)`.  But `ord_p(2)=d`, and the Mersenne exponent
`d` is an odd prime.  An odd-order cyclic subgroup cannot contain `-1`, a
contradiction.  Thus only `v=0` remains for `p>3`.  Then `D=p^e`; the bound
leaves only `(p,e)=(7,3)`, since `p^3>8193` for `p>=31`.  This has

\[
q=(7^3+1)/8=43,\quad q+1=4\cdot11,\quad11+1=12,
\]

which violates `r+1=2^z`.

For `p=3`, put `k=e-v`.  The transfer bound gives `1<=k<=8`, and eliminating
`q,r` gives

\[
3^v(2^{c+z+2}-3^k)=2^{c+2}+5.\tag{*}
\]

Since `v>=0`, equation (*) implies the effective bound

\[
2^{c+2}(2^z-1)\le3^k+5.
\]

`erdos1052-k3-simple-mersenne-small.py` exhausts precisely these bounded ranges using
integer arithmetic and rechecks the original equations.  The unique local
survivor is

\[
(p,e,q,r,c,z,v,D)=(3,5,61,31,1,5,0,243).
\]

So the finite local screen *does not itself exclude the branch*: it reduces
it to the already known transfer-243 core `3^5*61*31`.

## Binary closure

Two independently replayed certificates exclude the classified core under the compressed-supplier framework.

1. `research/erdos1052/erdos1052-pratt-transfer-replay.py` replays the
   exact PARI/GP scan for `1<=a<=80`.  The necessary weight conditions for
   `D=243` retain only `a=14,20,25`; each has a displayed supplier collision
   forcing a repeated prime outside `3^5` (or an excess square), so no such
   binary exponent survives.  This was replayed on 2026-12-01 and printed
   `[14, 20, 25]` followed by the successful collision check.
2. `research/erdos1052/erdos1052-uncapped-243-gap.md` documents the separate
   uncapped rational-abundance enumeration. The exact run of
   `erdos1052-transfer243-uncapped-gap.py --den 1000000000000000000 --states 10000000`
   proves an abundance gap which bounds an actual binary exponent by `a<=60`.
   Together with the finite scan it excludes the `D=243` core.

Multiple independent agents completed and audited the uncapped replay; its 3,766,907-state result and exact dependency coverage are recorded in the linked certificate.

## The complementary `a>=14` result

The small script deliberately covers only `a<=13`. Run it with `python3 erdos1052-k3-simple-mersenne-small.py`.  For `a>=14`, the prior
sole-repeated-base certificate in
`research/erdos1052/erdos1052-sole-core-terminal-exclusions.md` reduces this
same Mersenne-supplier simple-third-row branch to `p=3`.  Its complete local
classification is recorded in `research/erdos1052/erdos1052-p3-classification.md`:

* an exact residue computation excludes every positive return `v>0`;
* for `v=0`, elementary congruences reduce to `3^e+13=2^(z+3)`, and the cited
  complete Pillai-equation result leaves `e=5,z=5`, hence again
  `(q,r,D)=(61,31,243)`.

The independently replayed `erdos1052-p3-classification-check.py` reported
the advertised 9,600 first-pass residue survivors and no lifted survivor
modulo 65,537.  Therefore, conditional on the sole-repeated-base reduction,
the same transfer-243 closure covers the `a>=14` part as well.  The external
Pillai classification is an explicit mathematical dependency; the residue
check is not a Lean proof.

## Scope

This is a classification/exclusion only for the stated B=0, prime-cofactor,
simple-third-row Mersenne reduction: the script handles `a<=13`, and the
explicitly cited prior classification handles `a>=14`.  It relies on the
surrounding reductions and does not establish the original Erdős 1052
statement by itself.
