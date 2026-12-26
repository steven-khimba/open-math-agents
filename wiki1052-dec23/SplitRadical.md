# How much of a unitary perfect number can lie at fixed primes?

Let S be a fixed finite set of primes containing 2. Write n_S for the
part of n supported on S. For a unitary perfect n put m = ω(n),
L = log rad(n), and D(r) = number of distinct primes q dividing n
with r dividing q^e(q)+1, where e(q) = v_q(n). Logs are natural.

**Claim.** Along any sequence with m tending to infinity, if only
o(L/m) odd primes r have D(r) ≥ 2, then

    log n_S ≤ (1+o(1)) L.

In particular o(log m) such primes suffice. More precisely, if
log n_S ≥ (1+δ)L for fixed δ>0, then for all sufficiently large m
there is an odd ℓ in S and at least c L/m distinct primes r dividing n
with BOTH

    D(r) ≥ c L/m,      r ≡ 1 mod ℓ^ceil(c L/m),

where c>0 depends only on S and δ. This restriction allows an
unbounded number of distinct primes and does not bound v₂(n).

## Proof

For each q put J(q,ℓ)=v_ℓ(e(q)) when odd ℓ divides q^e(q)+1,
and zero otherwise. For any ε>0,

    log (q^e(q)+1)_S ≤ (1+ε) log q + O_{S,ε}(1)
                         + ∑_{odd ℓ in S} J(q,ℓ) log ℓ.             (1)

Indeed a contributing odd ℓ has ord_ℓ(q)=2d with d dividing e(q)
and e(q)/d odd. Lifting the exponent gives v_ℓ(q^d+1)+J(q,ℓ).
The first term equals v_ℓ(q−α) for the unique root α of X^d+1
reducing to q, since 2d divides ℓ−1 and the roots are simple.
At 2 an odd q with odd exponent uses α=−1, and all other cases
cost at most log 2. For unused places take α=0 if q is a unit
there and α=1 otherwise, so the distance is one.

Apply [Schlickewei's theorem, Bilu 2.3](https://arxiv.org/pdf/0907.2098#page=4)
to (q,1) with forms X,Y at infinity and X−αY,Y at each finite
place in S. The product of finite distances is at least q^(−1−ε)
apart from finitely many q, since each proper linear subspace
contains at most one such point and the root choices are finite.
Absorb exceptions into the constant. For S={2,3} this step is
elementary since both initial valuations come from q+1.

Sum (1) using ∏(q^e(q)+1)=2n. We have L≥log(m!), so m=o(L).
Taking ε=δ/4, the hypothesised excess forces ∑_q J(q,ℓ)≥bL
for one odd ℓ in S, where b=δ/(2∑_{odd ℓ in S} log ℓ).
If there is no odd prime in S the excess is impossible.

For each 1≤i≤J(q,ℓ) put x=q^(d ℓ^(i−1)). The integer

    (x^ℓ+1)/(x+1)

divides q^e(q)+1, is odd and has ℓ-adic valuation one. It exceeds
ℓ except when x=2 and ℓ=3. Indeed the alternating sum is at least
x^(ℓ−2)(x−1)+1, which suffices for x≥3 or ℓ≥5. Thus except for
at most one pair (q,i), choose a prime r≠ℓ dividing the quotient.
It divides n and cannot divide x+1 by reduction of the quotient
modulo x+1. Hence ord_r(x)=2ℓ, which forces v_ℓ(ord_r(q))=i.
In particular r≡1 mod ℓ^i, and for fixed q all chosen r are distinct.

Set t=bL/(4m). Discard i<t at a cost of at most mt pairs, then
discard r with D(r)<t at a cost of at most mt more. At least
bL/2−1 pairs survive. Each r occurs at most m times, giving at
least t distinct r for large m. Take c=b/4. This proves both claims.

## Remaining issue

Even the case log n_S ≤ L for every fixed S along a sequence is
compatible with growing a=v₂(n) if new primes keep entering n.
Nor have we excluded the many shared divisors in the other case.
This is a written argument with no claim of priority or formal verification.
