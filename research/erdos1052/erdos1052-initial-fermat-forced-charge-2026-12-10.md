# The full seed forces a repeated charge beyond two visible arms

This note applies the complete binary seed product to a selected arm that has
already filled the simple column at 3.  At every even binary exponent, the
initial Fermat factor forces a new even-exponent repeated seed base, unless
the known supplier of 3 belongs to that initial factor.  The repeated row's
successor then forces another simple arm or repeated charge.

This is an infinite-scope obstruction, not a proof of a uniform boundary
bound.  It proves that the exact two-arm countermodel in
[`erdos1052-shared-seed-two-deep-arms-countermodel-2026-12-10.md`](erdos1052-shared-seed-two-deep-arms-countermodel-2026-12-10.md)
cannot be a complete binary forest with only its two visible boundary ends.

## The initial Fermat factor

Let `N` be unitary perfect, let `a=v_2(N)` be even, and put

\[
 t=v_2(a),\qquad k=2^t,\qquad F_t=2^k+1.
\]

Since `a/k` is odd,

\[
 F_t\mid 2^a+1.                                      \tag{1}
\]

Moreover `t>=1`, so `k` is even and

\[
 F_t\equiv2\pmod3.                                   \tag{2}
\]

In the prime factorisation of `F_t`, the total multiplicity of primes
congruent to 2 modulo 3 is therefore odd.  In particular there is a prime

\[
 q\mid F_t,\qquad q\equiv2\pmod3.                    \tag{3}
\]

No factorisation of `F_t` is needed to obtain this witness.

## A saturated simple 3 forces an even exponent at the witness

Suppose the base 3 is simple in `N`, and its unique incoming odd supply is
already furnished by a selected row `s^h`.  Assume `s` does not divide
`F_t`.  Choose `q` as in (3).  The seed gives positive input to the
`q`-column, so `q` is a base of `N`; write its row as `q^e`.

If `e` were odd, then

\[
 q^e+1\equiv0\pmod3.
\]

The row at `q` would give a second incoming copy to the already full simple
3-column.  It cannot be the known supplier, because `q|F_t` and `s` does not.
Thus `e` is positive and even.  Consequently

\[
 \boxed{q\text{ is a new repeated seed base of even exponent}.}    \tag{4}
\]

For a fixed supplier prime `s`, the exception `s|F_t` can occur for at most
one value of `t`, because distinct Fermat numbers are pairwise coprime.
Hence (4) applies at every even dyadic phase except possibly one in any
family retaining the same selected supplier of simple 3.

This is a full-seed conclusion: the selected arms need not contain `q`, and
the remaining factors of `2^a+1` may be allocated arbitrarily.

The parity step is a special case of the general saturated-column mechanism
in `erdos1052-phase-forced-even-repeats-2026-12-10.md`.  The additional
content here is that the complete initial Fermat factor guarantees such a
witness at every even phase without knowing its factorisation, and that
closing the forced repeated row yields the further boundary alternative
below.

## The repeated witness forces another component

Because `e` is even and `q` is odd,

\[
 M=\frac{q^e+1}{2}
\]

is an odd integer greater than one.  It is not divisible by 3, since
`q^e+1=2 mod 3`.  Choose a prime `r|M`.  The row `q^e` supplies the
`r`-column.

The prime `r` cannot be an already occupied simple base: every simple column
has exactly one supplier, and its existing supply would be overfilled.  Thus
either `r` is a new repeated base, or it begins a new simple descendant
component.  In the latter case that finite component eventually terminates
at a repeated base and contributes a new simple terminal.  Therefore (4)
strengthens to the structural alternative

\[
 \boxed{\text{one new repeated seed charge }q
        \text{ and at least one further boundary arm or charge}.}  \tag{5}
\]

The supplier needed to finish the `q`-column may belong to this same new
component; (5) does not claim two independent components.

## Exact application to the two deep arms

For the exact common exponent in the two-arm countermodel,

```text
a = 7578504093243195190575464619488215413826836578638962,
```

one has `v_2(a)=1`.  Thus the initial factor is

\[
 F_1=2^2+1=5.
\]

The first visible arm contains the exact supply

\[
 383+1=2^7\cdot3,                                    \tag{6}
\]

and the common seed does not supply 383.  Hence 383 is the already selected
unique supplier of simple 3 and is disjoint from `F_1`.

Odd-prime LTE gives the seed valuation

\[
 v_5(2^a+1)=v_5(2^2+1)+v_5(a/2)=1,                 \tag{7}
\]

because `5` does not divide `a/2`.  Therefore a putative completion must
have a row `5^e` with even `e>=2`, and it must obtain at least one additional
copy of 5 from an odd row outside the two displayed arms.  Its successor has
the nontrivial odd part `(5^e+1)/2`; at the minimum exponent `e=2` this is
13.  More generally it forces the additional boundary alternative (5).

The visible forest already has two simple terminals, 3 and 31.  Any
completion of this exact seed fragment therefore has at least the repeated
base 5 and at least one additional repeated base or simple terminal.  In the
boundary notation `K=|R|+|T|`, this proves

\[
 K\ge4                                                   \tag{8}
\]

for every completion containing the fragment.  This does not contradict a
bounded-`K` escape, but it proves that the apparent two-boundary geometry is
not closed under the full seed product.

The companion replay
[`erdos1052-initial-fermat-forced-charge-replay.py`](erdos1052-initial-fermat-forced-charge-replay.py)
checks the exact phase, seed valuation, selected supply, and modular controls.
