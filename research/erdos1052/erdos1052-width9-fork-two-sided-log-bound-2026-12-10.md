# Excluding the width-nine nonreturning fork

This concerns the [two-repeat nonreturning fork](erdos1052-width9-anchor-nonreturning-fork.md)
over either anchor. The exponent `f` is an odd prime. Write
`q^f+1=2^c 3^u s t`, `s+1=2^d 3^v`, `t+1=2^m 3^w`,
where `u+v+w≤3`. The daughters are distinct simple primes.
Set `H_f(q)=(q^f+1)/(q+1)`, `i=v₃(q+1)`, and let
`j=1` when `i>0` and `f=3`, and 0 otherwise. LTE gives
`u=i+j`. A daughter outside the baseline has order `2f`
modulo that daughter and is at least `2f+1`.

## No fork with both daughters outside the baseline

Here `q+1=2^c3^i` and `H_f=3^jst`. First suppose `j=0`
and arrange `d≤m`. Write `s=2kf+1` with `k≥1` and
`r=v₂(q−1)−1`. The identity
`H_f−1=q(q^(f−1)−1)/(q+1)` and LTE give
`v₂(H_f−1)=v₂(f−1)+r`. Since `st≡1 mod 2^d`, this implies
`d≤v₂(f−1)+r`. Consequently `k<3^v·2^(r−1)`. The identity
`2^(d−1)3^v=kf+1` implies that `k+1` is divisible by
`2^min(d−1,d−r)` when the exponent is positive. Thus both `d`
and `s` are effectively bounded in terms of just `r,v`.
For `c≥2`, `r=0`. For `c=1`, use the actual possible
`q=2·3^i−1` and `i≤3`. The small daughter bounds `f`.

For each such `s,f` let `b=v₂(f+s)`. If `c>b`, then
`H_f+s≡f+s mod 2^c` and `H_f+s=s·3^w·2^m` give `m=b`.
Now `H_f<s·27·2^b` and `H_f>q^(f−1)/2` bound `c`.
The [exact replay](../../experiments/w9_nonbaseline_fork.py) finds
one tuple before filtering the anchor, namely
`(f,q,s,t)=(5,7,11,191)` with three-adic cost 2. It collides
with the `(27,7)` anchor and exceeds the budget of `(9,5)`.

For `j=1`, `f=3` and `i=1` or 2. Both daughters have order 6,
so they are 1 modulo 3 and `v=w=0`. They are distinct Mersenne
primes, so `v₂(st−1)=min(d,m)`. Since `H_3−3=(q+1)(q−2)=3(st−1)`,
that minimum equals `c`. Accordingly `s=2^c−1` after interchanging
the daughters if needed. But `q≡3^i−1 mod s` makes `H_3` equal
to 3 or 57 modulo `s`. Neither is divisible by a Mersenne prime
greater than 3. This excludes the last case.

## Effective bound when one daughter is on the baseline

Take `q+1=2^c3^i s` and `H_f=3^j t`. For every fixed `f`,
the following bound is enough to enumerate completely. Put
`b=v₂(f+3^j)`. If `c>b`, reducing
`H_f+3^j=3^(j+w)2^m` modulo `2^c` gives `m=b`.
Consequently `H_f<3^3·2^b` and `H_f>q^(f−1)/2` bound `c`.
At fixed `c,i`, put `D=2^c3^i` and `q₀=−D−1`. Then
`q=q₀+2^(c+d)3^(i+v)`. Set `V=v₂(H_f(q₀)+3^j)`.
As soon as `c+d>V`, the polynomial congruence forces `m=V`.
The increasing function `H_f(q)` then gives an exact stopping
test when it exceeds `3^(j+w)2^V`. This is the basis of
[the fixed-exponent replay](../../experiments/w9_tight_fixed_exponent.py).

A bound on `f` itself follows by combining a two-adic and a real
logarithmic form. Assume `f≥7`, so `j=0`.
If `c>v₂(f+1)`, then `H_f+1≤27(f+1)` by the preceding argument.
This contradicts `H_f>5^(f−1)/2` at every `f≥7`.
Thus `2^c≤f+1` and `D≤27(f+1)`.

Write `L=log(2f)`, `A=D+1`, `B=D−1`.
At the shifted origin the exact identity is
`D·(H_f(q₀)+1)=A^f+B`. Both `A,B` are positive odd integers,
and `A^(2f)B^(-2)≠1`, including when `B=1`.
If `B=1`, LTE directly gives
`v₂(A^f+1)=v₂(A+1)` for odd `f`. Otherwise the rational
`p=2`, two-factor case of
[Yu's estimate as stated in Theorem G](https://www.birs.ca/workshops/2012/12ss131/files/bugeaud_LFL.pdf#page=6)
gives

    V ≤ v₂(A^f+B) ≤ v₂(A^(2f)B^(-2)−1)
      < 10^12 · log(A) · log(B) · L < 9·10^12 L³.

For the numeric coefficient, put `n=2`, `p=2` and field degree 1
in Theorem G. Its prefactor is
`(16e)^6 · 2^(5/2) · (log 4)^2 · 2/(log 2)^2`,
which is less than `44^6·48 < 10^12` by `e<11/4` and
`sqrt(2)<3/2`. The two bases are rational units at 2, the
height parameters are `log A, log B`, and the coefficient bound
is `2f`. The height estimates follow from
`A,B≤28(f+1)<(2f)^3` for `f≥7`.
When `B=1`, the LTE alternative also satisfies the displayed
final bound on `V`.

If `c+d≤V`, then `q+1≤27·2^V` from the exact expression in
`d` and the budget. Otherwise `m=V` and
`q^(f−1)/2 < H_f+1 ≤27·2^V`. Either way
`log q < 10^13 L³`.

Finally the positive real logarithmic form is

    log((q+1)3^w 2^m / q^f)
      = log(1+(q+2)/q^f) < q^(2−f).

The largest absolute coefficient is at most `2f log q`, since
`2^m≤H_f+1≤q^f+1` and `q≥5`. Its logarithm plus 1 is
less than `17L`. Apply
[Matveev's real estimate as stated in Theorem A](https://www.birs.ca/workshops/2012/12ss131/files/bugeaud_LFL.pdf#page=2)
with rational bases `q+1, 3, 2, q`, omitting 3 if `w=0`.
The degree-one prefactor in Theorem A is at most `2·30^8·5^6<10^17`
for at most four factors. The extra height factors `log 2` and
`log 3` have product less than 1. When 3 is omitted the sole
extra height is `log 2<1`. Here `log B_re≤L+log(log q)`
for the real coefficient bound `B_re=2f log q`, so
`1+log B_re<31+4L<17L` since `L>5/2`.
Comparing bounds and using `log(q+1)≤2log q` gives
`f<10^32 L^4`. Already at `f=2^140` this fails, and
`f/log(2f)^4` increases thereafter. The cutoff comparison follows
from `10^32·141^4<2^140` and `log 2<1`.
Hence **f is less than 2^140**.

The analytic result makes the fork effectively finite for both anchors.
The direct range is too large to enumerate. The lifting argument
below compresses it to a small exact modular replay.

## Closing the effective range by two-adic lifting

The two-adic bound on `V` can be reduced drastically using
the already obtained bound on `f`. For fixed `c,i`, the assertion
`V≥U` is exactly the congruence

    (1+D)^f ≡ 1−D (mod 2^(c+U)).

For `c≥2`, the base is 1 modulo 4. For `c=1`, put
`f=2k+1`, divide by `1+D`, and use the square as base.
For any base `b≡1 mod 4`, with `r=v₂(b−1)`,
LTE gives `v₂(b^(2^k)−1)=r+k`. Starting modulo `2^r`,
each additional bit therefore either keeps the current exponent
or adds the next power of 2. This determines all solutions modulo
the exact period `2^(K−r)` at precision `K`.

The [lifting replay](../../experiments/w9_baseline_exponent_lift.py)
starts from `f<2^140` and finds no solution with `V≥256` for
any `c≤140`, `0≤i≤3`. As above, `q<27·2^V` whether
`c+d≤V` or `m=V`. Insert this bound directly into the real
logarithmic inequality to get `f<2^74`. A second lift excludes
`V≥160` under that exponent bound, giving `f<2^73`.
For clarity, if `f<2^b` and `V<U≤256`, then
`log q<U+4` and `1+log(max(f,m,1))<b+9`.
The replay checks the resulting crude real bounds using integers.

The fixed-exponent replay excludes all 1,229 odd prime exponents
through 10007 for both anchors, with no bound taken from an empirical
cost box. Now suppose `f>10007`. The inequality
`H_f>5^(f−1)/2` and `H_f+1=3^w2^m` force `m>320`.
Since `V<160`, this implies `c+d≤V<160`.
Hence `q=2^c3^i(2^d3^v−1)−1` lies in a finite list given by
`1≤c≤73`, `1≤d<160−c`, and `i+v≤3`.
For each of the 88,184 resulting pairs `(q,c)` after excluding
`q<5` and `s≤3`, solve

    q^f ≡ −q−2 (mod 2^320)

by the same lift with `f=2k+1`. This congruence follows from
`q^f+q+2=(q+1)3^w2^m`. The replay checks that the period in `f`
is at least `2^73` whenever the congruence is solvable. No lifted
class contains an `f` in the required interval with
`2^c | f+1`. No primality screening is needed in this last step.

Together the arguments **exclude the nonreturning fork for both
width-nine anchors at all costs and all prime exponents**. They use
the established reduction to prime `f` in the cited fork notes.
They do not address width-nine configurations outside that fork.

### Replays

```sh
python3 -B experiments/w9_nonbaseline_fork.py
python3 -B experiments/w9_tight_fixed_exponent.py 10007 --budget 1
python3 -B experiments/w9_tight_fixed_exponent.py 10007 --budget 3
python3 -B experiments/w9_baseline_exponent_lift.py
```
