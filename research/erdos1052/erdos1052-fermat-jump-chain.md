# Fermat-factor jumps across the missing F20 and F24 stages

This is a finite necessary-condition certificate for the remaining repeated-third-row Mersenne branch of Erdős 1052. It is not a contradiction and does not resolve the problem.

Let
\[
p=2^d-1,\qquad q=2^c-1,\qquad r=2^z-1,
\]
where `d,c,z` are prime, and suppose
\[
H_e(p)=q,\qquad H_f(r)=p^v,\qquad
H_n(x)=\frac{x^n+1}{x+1}.
\]
The preceding reduction proves
\[
e\equiv-1\pmod {2^d},\qquad f\equiv-1\pmod {2^z},
\]
and the earlier checked Fermat-factor ladder proves
\[
d,c,z\equiv1\pmod {2^{20}},\qquad z\ge7{,}340{,}033.
\]
It also proves that the odd part of `d-1` is at least `z`.

The [exact finite replay](erdos1052-fermat-jump-chain.gp) strengthens the congruence to
\[
                    d,c,z\equiv1\pmod {2^{65}}.       \tag{1}
\]

## The jump criterion

Suppose at one stage that the three indices are 1 modulo `2^k`. Let `L` be a checked prime divisor of the Fermat number `F_j`, with `j>=k`, and with
\[
                         \operatorname{ord}_L(2)=2^{j+1}.
\]
There are exactly `2^(j+1-k)` possible lifts of each index modulo `2^(j+1)`. The replay enumerates their corresponding Mersenne residues
\[
 A_t=2^{1+t2^k}-1\pmod L.
\]
Every denominator `A_t+1` is checked nonzero.

Put `s=v_2(L-1)`. In every replay row `s<=67`, while the established lower bounds on `d,z` are much larger. The exponent congruences therefore give
\[
                         e,f\equiv-1\pmod {2^s}.       \tag{2}
\]

For a candidate base residue `A` and target power `Y`, write
\[
                         \operatorname{ord}_L(A)=2^u o,
 \qquad o\text{ odd}.
\]
Since `u<=s`, exponents `x=-1 mod 2^s` give exactly the coset
\[
                         A^{-1}\langle A^{2^s}\rangle,
\]
and the subgroup has order `o`. The multiplicative group modulo the prime `L` is cyclic, so
\[
 A^x=Y\text{ for some }x\equiv-1\pmod {2^s}
 \quad\Longleftrightarrow\quad
                         (YA)^o=1\pmod L.             \tag{3}
\]
This is the exact test used by the replay; it does not assume a discrete logarithm.

For the supplier equation, `H_e(A)=C` is equivalent to
\[
                         A^e=C(A+1)-1.
\]
Testing (3) for every ordered pair of lifted residues leaves only `A=C=1` in every row. Thus `d,c` take the residue-one lift. With `p=1 mod L`, the reverse equation has right side `p^v=1` for every odd `v`; hence `H_f(R)=1`, equivalently `R^f=R`. The same test leaves only `R=1`, so `z` takes the residue-one lift as well.

## Checked chain

Each row independently verifies an ECPP primality certificate for `L`, the divisibility relation `2^(2^j)=-1 mod L`, the exact order of 2, all lifted residues and both equations.

| Fermat stage | checked prime factor `L` | lift | choices | `v2(L-1)` |
|---:|---:|---:|---:|---:|
| 21 | 4485296422913 | 20 to 22 | 4 | 23 |
| 22 | 64658705994591851009055774868504577 | 22 to 23 | 2 | 24 |
| 23 | 167772161 | 23 to 24 | 2 | 25 |
| 25 | 25991531462657 | 24 to 26 | 4 | 29 |
| 26 | 76861124116481 | 26 to 27 | 2 | 29 |
| 27 | 151413703311361 | 27 to 28 | 2 | 30 |
| 28 | 1766730974551267606529 | 28 to 29 | 2 | 36 |
| 29 | 2405286912458753 | 29 to 30 | 2 | 31 |
| 30 | 640126220763137 | 30 to 31 | 2 | 32 |
| 31 | 46931635677864055013377 | 31 to 32 | 2 | 33 |
| 32 | 25409026523137 | 32 to 33 | 2 | 34 |
| 36 | 2748779069441 | 33 to 37 | 16 | 39 |
| 37 | 701179711390136401921 | 37 to 38 | 2 | 39 |
| 38 | 6597069766657 | 38 to 39 | 2 | 41 |
| 39 | 46179488366593 | 39 to 40 | 2 | 41 |
| 40 | 326895348124320718380574179329 | 40 to 41 | 2 | 42 |
| 42 | 1529992420282859521 | 41 to 43 | 4 | 45 |
| 43 | 7482850493766970889994241 | 43 to 44 | 2 | 45 |
| 48 | 2408911986953445595315961857 | 44 to 49 | 32 | 50 |
| 52 | 74201307460556292097 | 49 to 53 | 16 | 54 |
| 55 | 4179340454199820289 | 53 to 56 | 8 | 57 |
| 58 | 219055085875300925441 | 56 to 59 | 8 | 61 |
| 61 | 4057181540151185357230047233 | 59 to 62 | 8 | 66 |
| 62 | 12857380619375557476353 | 62 to 63 | 2 | 64 |
| 63 | 1328165573307087716353 | 63 to 64 | 2 | 67 |
| 64 | 2634732075339197803231444993 | 64 to 65 | 2 | 67 |

The jumps at `F21`, `F25`, `F36`, `F42`, `F48`, `F52`, `F55`, `F58` and `F61` bypass Fermat stages for which no factor was used. In particular, no factor of `F20` or `F24` is needed.

## Numerical consequence and scope

The first five positive numbers `1+j*2^65` are composite; the replay checks a proper divisor of each. Therefore the prime Mersenne index satisfies
\[
                         z\ge221{,}360{,}928{,}884{,}514{,}619{,}393.
\]
Since the odd part of `d-1` is at least `z`, (1) gives
\[
 d\ge2^{65}z+1
  \ge8{,}166{,}776{,}806{,}102{,}523{,}123{,}157{,}884{,}066{,}509{,}856{,}178{,}177.
\]

These are only necessary conditions in the narrow repeated-third-row Mersenne branch. The replay has not searched indices of this size and supplies no existence or nonexistence conclusion. The checked chain currently stops after the `F64` factor; continuing it requires another known Fermat factor with a manageable residue gap whose complete lift table again has a unique residue-one solution.

Run `python3 erdos1052-fermat-jump-replay.py` for a wrapper that also fails if PARI reports an error or does not reach both final checks.

Subsequent work combines the elementary bound with a published two-logarithm theorem to [exclude this branch](erdos1052-repeated-mersenne-exclusion.md).
