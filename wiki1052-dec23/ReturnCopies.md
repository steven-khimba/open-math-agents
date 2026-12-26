# Simple primes cannot return a positive fraction at a large exponent

Let r be any odd prime, e≥2 and p range over distinct primes dividing
r^e+1 with p+1=m r^h, h≥1, m even, r∤m. All logs are natural.
For fixed m we have the uniform bound

    Σ_p h ≪ e log m · log log(3e)/log(2e) + √(e log m) τ(e).       (1)

Thus even summed over m≤√log e these simple returns account for o(e)
copies. The bound is local, independent of perfectness and uniform
in r. For m=2 the last term can be dropped.

## Proof

Set d=ord_p(r)/2. Then d divides e, e/d is odd and p≡1 mod 2d.
By m r^h≡1 modulo p, the residues of all m^i r^j lie in the same
subgroup of order 2d. Count such integers for

    0≤i≤h log r/(2 log m),     0≤j≤h/2.

All are distinct by coprimality, and at most r^h<p. The rectangle
therefore gives h² log r<8d log m.

At fixed m,d the relation (m/2)r^h≡1 modulo d forces the positive
h into one progression of step ord_d(r)≥log(d+1)/log r (step 1
at d=1). If B=√(8d log m/log r), the sum of h is at most

    B + B² log r / log(d+1).

For m=2 all h are multiples of the step, removing the B term.
Summing uses Σ_{d|e} d/log(d+1) ≪ e log log(3e)/log(2e).
Indeed d≤√e costs O(√e τ(e)); above that use
Σ_{g|e}1/g ≪ log log(3e) by the Euler product and Mertens
(split primes at log e). The ordinary divisor bound τ(e)=e^o(1)
then gives the stated o(e) result.

## A consequence for every fixed set of bases

Let n be unitary perfect. Fix a finite set S of primes containing
2 and write E=Σ_{r∈S} e_r log r, A=e_2 log 2, using e_r=0
for absent primes. Suppose E grows. Let W_S be the sum of log p
over simple odd primes p supplied by a row in S for which some
odd prime q dividing p+1 does not return directly to p. Then

    log n ≥ 3E − min(A,E−A) − W_S − o(E)
          ≥ (5/2)E − W_S − o(E).                                  (2)

In particular, without one-way payments, every fixed set of bases
occupies at most 40% of the total log height asymptotically.
This is a log-weight conclusion. Small reciprocal weight in W
does not by itself control W_S.

To prove it, the distinct primes outside S dividing the successors
of present S rows have total log weight E−o(E). Indeed the
[abc estimate](HighCut.md#repeated-copies) loses o(E) by passing
to radicals since S is fixed. For different r,t in S the gcd of
r^e_r+1 and t^e_t+1 has logarithm o(E) by the
[Corvaja–Zannier S-unit gcd bound](https://arxiv.org/pdf/math/0311030)
applied to the multiplicatively independent r^(2e_r),t^(2e_t).
There are boundedly many pairs. Removing S itself costs O_S(1).

Among these outside primes the simple ones are of three kinds.

* One-way primes cost W_S.
* Simple Mersenne primes have total log weight at most A+log 2
  by the binary valuation equation. The binary row supplies no
  Mersenne prime other than possibly 3, since 2 has odd order
  at every larger Mersenne prime. Thus their weight is also at
  most E−A+O_S(1).
* Every remaining simple prime is p=2r^h−1 for a returning base
  r by [quadratic reciprocity](OneWayPairs.md). Its unique supplier
  is that r and hence lies in S. Formula (1) with m=2 shows that
  their total log weight is o(E), using log p≤h log r+log 2.

Every other outside prime in the union occurs to exponent at least
two. Count the fixed rows at height E and the union twice except
for the simple primes. This proves (2). The proof also gives the
stronger first line if the binary share is far from one half.

[Local arithmetic checks](check_high_cut.py) test the root bound,
collision inequality and progression spacing ([output](high_cut.log)).
They do not verify the asymptotic deductions.
