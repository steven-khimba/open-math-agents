# The large even exponent branch for the `3^11` core

If the normalized fixed-core balance holds for `q=3`, `e=11`, and `a=2^t m` with `m` odd and `t≥25`, then `m=1`. The certificates do not bound `t` when `m=1`.

## Arithmetic reduction

Put `X=2^(2^t)` and factor the binary seed into `F_d=Φ_(2d)(X)` for `d|m`. The general cyclotomic decomposition and the small-prime chain bounds are in [the proof notes](../../cyclotomic/seed-packet-bounds.txt) and [the charge bounds](../../cyclotomic/q3-charge-bounds.md). The core consumes three charges and its ordinary support is `{7,17,67,83,331,661}`. The binary seed and its packets therefore have eight charges in total.

For a packet with charge `J`, write `R_J=3^J/2^floor(log₂(3^J))`. The normalized gain is exactly `R_J/U_d`, where `U_d=F_d/X^φ(d)`, because `U_d` is within `1/X` of 1 in the multiplicative bounds, and the gain belongs to `[1,2)`. For `J=0` only the neutral negative packets can occur, and their dyadic coefficient is 1. The equality `∏U_d=1+1/X^m` implies that the product of the `R_J` is exactly `R_8=6561/4096`.

The Fermat packet `F_1=X+1` spends at least three. Its gain for charge 3 or 5 alone exceeds the entire available gain, so its charge is 4, 6, 7, or 8. If `m>1`, at least one other packet charges. The charge multisets allowed by the exact dyadic product and total charge 8 are `(4,4)`, `(4,2,2)`, `(6,2)`, and `(7,1)`, with the Fermat packet listed first. Charge 1 outside the Fermat packet requires 7 by the chain bound, but 7 is in the core. Thus `(7,1)` is impossible.

For Fermat charge 4, its gain is `(81/64)/(1+1/X)`. The first gap certificate excludes this gain at charge at most 4, since after scaling by `2/(81/64)` its value lies in `(2−2^-60,2)`.

It remains to consider `(6,2)`. The charge-2 ordinary support contains one of the two finite families in `q3-e11-charge2-check.py`. Thus the Fermat support excludes either `{11,47,127,751}` or `{23,31,47,61,367}`. Since `F_1≡2 mod 3`, at least one Fermat seed prime `r≡2 mod 3` supplies 3 through its shift. It is an ordinary top vertex, so deleting it preserves downward closure and saves at least one charge. Also `ord_r(2)=2^(t+1)`. For `t≥2` this implies `r≡1 mod 8`, so 2 is a quadratic residue modulo `r`. Therefore `2^(t+2)` divides `r−1`.

For `t≥56` this already gives `r>2^57`. For `33≤t≤55`, the exhaustive modular scan checks every possible `r≤2^57` in the required class, except definite small composites. The only candidates are at `t=36,38`. Both force a duplicate ordinary supplier in the fixed-core balance. For `25≤t≤32`, the replay checks a pair of finite supplier paths giving a collision. Those eight path witnesses come from [Hargrave's archived Fermat data](https://doi.org/10.5281/zenodo.24713536). Their divisibilities and primality certificates are replayed here independently.

In the surviving cases `r>2^57`. The remaining gain is
[
  rac{729/512}{(1+1/X)(1+1/r)}.
]
After scaling by `2/(729/512)`, its deficit from 2 is strictly less than `2/X+2/r<2^-56`. The second and third gap certificates exclude this normalized value under the two respective sets of forbidden primes with budget 5.

## Replay

Run `python3 replay.py` with a C++20 compiler and GMP. Set `GMP_PREFIX` to the GMP installation root if needed. The Python checks use integer arithmetic and exact fractions. The C++ checks bound gains using directed integer rounding, only reject a prime candidate when GMP certifies compositeness, and discard no search branch solely because a resource limit was reached. The node counts are 489,622, 912,080, and 87,407. This is a computer-assisted partial result.

## The case (v_2(a)=1)

The [Aurifeuillean factor bounds](../../cyclotomic/q3-t1-aurifeuille.md) give
(a=2ell^h), with (ellge19) prime and (hle2). If (ellge129)
then (h=1). With (h=1), the undivided Aurifeuillean factor spends
either 4 or 2 units of charge. Its gain is strictly on one side of
(81/64) or (9/8), respectively. The relative correction is
(1pm 2^{-(ell-1)/2}+2^{-ell}). For (ellge129), either sign
lies within the directed exclusion width (2^{-60}) after scaling to
2. The factor cannot contain 5, which belongs to the first seed
packet. The four final replay jobs check both signs and both targets
with this exclusion. Thus (ell<129), and the elementary bound
(hle2) now gives (ale2cdot127^2=32258).

In addition, (t=2,4,9) are impossible for this core. At (t=2), the
Fermat seed demands 17 already in the core. At (t=4), the seed
65537 demands 331 already in the core. At (t=9), a Fermat seed
prime divisor 2424833 demands 1259, which demands 7 already in the core.
