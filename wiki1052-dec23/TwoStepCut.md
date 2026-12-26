# A two-step obstruction from the exponents alone

Let n be unitary perfect. Write e_r=ν_r(n), H_r=e_r log r and
use natural logs. Choose a set G of prime divisors, with
E=Σ_G H_r→∞. We allow either

* G taken from a fixed finite set of primes, or
* any number of moving primes with e_r≥F(r) from [HighCut](HighCut.md).

A union of the two kinds is also allowed. There is **no hypothesis
on one-way payments**, on simple primes or on sharing of suppliers.
For any T⊆G put H(T)=Σ_{t∈T} H_t. For r∈G form the set J_r of
odd primes in T, deleting r itself if r≡3 mod 4 and e_r is odd.
If 2∈T, r≡1 mod 4 and e_r is odd, adjoin r to J_r even
when r is not in T. Define

    b_r(T) = ∏_{t∈J_r} (1−t^(−ν_t(e_r))),

with an empty product of one. Replace b_r by zero if 2∈T,
r≡3 mod 4 and e_r is odd. Then uniformly in T,

    log n ≥ E + H(T) + Σ_{r∈G} b_r(T) H_r − o(E).                 (1)

Equivalently one can add to 2E the largest positive deficit

    max_{T⊆G} [H(T) − Σ_{r∈G}(1−b_r(T))H_r].

The empty set gives zero. For fixed primes the proof is elementary
and does not require abc. For moving G the only abc input is
[the internal weight estimate](HighCut.md).

## Why a payment cannot come back in two steps

For an odd q dividing r^e+1 with e=e_r put d=ord_q(r)/2.
Then d|e with e/d odd and q≡1 mod 2d. Whenever t|d is an odd
prime, no power of q plus one is divisible by t. We will count
the copies at q for which **all** t in J_r divide d.

The deleted self-target cannot be reached either. If r≡3 mod 4
and e odd, then (r/q)=(−1/q), so (q/r)=1 by quadratic reciprocity.
Thus q^f≡−1 mod r is impossible for every positive f.

If 2∈T and b_r is nonzero, q pays at most two binary copies.
For even e we have q≡1 mod 4, so it pays just one. For r=2
we cannot have q≡7 mod 8 since 2 would have odd order there.
In this binary-source case the binary valuation of q^f+1 is
at most two by parity and odd-power factorisation. Finally if
r≡1 mod 4 and e is odd, the added condition r|d ensures
q≡1 mod r. Thus (−1/q)=(r/q)=(q/r)=1, so q≡1 mod 4 and
again the binary valuation is one.

## Exact count up to a uniform lower-order term

If some t∈J_r does not divide e, b_r=0 and there is nothing to
count. Also skip rows set to zero by the binary rule. For each
subset I of J_r put m_I=∏_{t∈I} t^ν_t(e). The odd prime q
avoids every t∈I in d exactly when q divides r^(e/m_I)+1.
Indeed m_I is odd, so when d divides e/m_I the quotient is
odd. The valuation there is the original valuation minus ν_q(m_I)
by lifting. Consequently the log weight with the **original**
multiplicities in this intersection is

    H_r/m_I + O(log(2r)+log e).

Indeed lifting costs at most log m_I, while the power of 2 in
the shorter row is at most r+1. Inclusion-exclusion shows the
weight of the counted copies is

    b_r(T) H_r + O(2^ω(e) (log(2r)+log e)).                        (2)

The error is o(H_r) uniformly as e grows by the elementary divisor
bound. For any fixed exponent cutoff the rows below it belong to
a bounded set of primes by the hypotheses on G. Hence the total
error is o(E), independently of the size and choice of T.

## Passing to the whole collection

Payments inside G have total log weight o(E). For fixed bases
this follows by lifting at each fixed pair, with the binary
valuation bounded for a fixed odd source. For the union, insert
all fixed bases meeting the high threshold into the high set.
The remaining fixed rows have bounded total input and output.

Let B be the set of outside primes q receiving at least one of
the counted payments. All counted copies reaching them together
have weight at least Σ b_r H_r−o(E). Since the full weight at
each outside q covers the sum of those copies, even with multiple
suppliers,

    Σ_{q∈B} H_q ≥ Σ b_r H_r−o(E).

Every member of B pays nothing to T except possibly two binary
copies. Their number is o(E) because each receives at least one
copy and their distinct prime product has log at most E+log 2.
The factorial bound suffices. Thus outside rows not in B must
pay H(T)−o(E) to T. Their total output is at most their own
height plus log 2, using the full abundance identity. Adding the
three disjoint sets G, B and the remaining rows proves (1).

## Examples with no assumptions about the simple primes

Let G consist of 2 and an odd r≡3 mod 4 dividing n. Set
a=e_2, b=e_r, A=a log 2, C=b log r, E=A+C and k=ν_r(a).

* If b is odd, T={2} and T={r} give respectively the deficits
  A−C and C−A/r^k. Their maximum is at least
  (1−r^(−k))/(3+r^(−k)) times E, by minimising over A/E.
  In particular for r=3 and 3|a the fixed pair occupies at
  most 5/11 of the total log height asymptotically.
* If b is even then T={2} gives a deficit A. Taking T=G gives
  the deficit (1−r^(−k))A+(1−r^(−ν_r(b)))C. In particular if
  r divides both exponents the pair occupies at most
  1/(3−1/r)+o(1) of the total log height.

For G={2,r} with r≡1 mod 4, T={2} always gives a deficit
of at least A−C/r^ν_r(b), even for odd b. If r divides both
a and b, then T=G gives the same 1/(3−1/r) ceiling as above,
**without any parity restriction** on b. For instance, for r=5
this is 5/14 and no hypothesis on one-way payments is needed.

More generally if all exponents of odd rows of G are even
and every odd t∈G divides every exponent in G to a power
t^ν_t(e_r) with Σ_{odd t∈G} t^(−ν_t(e_r))=o(1) uniformly in r,
then T=G gives log n≥(3−o(1))E. Thus routing through intermediaries
cannot restore a two-layer system in this regime. The inequality
still permits large collections outside G and therefore does
not prove finiteness.


[Local checks](check_two_step_cut.py) test the intersection identities,
the forbidden transfers on the five known examples, and the Mersenne
order condition ([log](two_step_cut.log)). The asymptotic deductions
are written proofs.
