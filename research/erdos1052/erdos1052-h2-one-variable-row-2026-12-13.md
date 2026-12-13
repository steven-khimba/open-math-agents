# One unrestricted row and arbitrarily many Mersenne primes

Fix an odd integer C. There are only finitely many unitary perfect numbers

    n = 2^a C X ∏_{t in I} (2^t−1),      a>0,

where X is one odd full prime power and the other displayed factors
after X are distinct simple Mersenne primes of odd prime indices,
all coprime to CX, with gcd(C,X)=1. Neither the number nor the
indices of these primes are bounded in advance. No abc is needed.

Indeed write H for the unitary divisor sum of C. Put P=∏(2^t−1)
and S=Σ t. Valuations give a=S+c with c=v₂(H)+v₂(X+1)−1.
For large a, 2^a+1 divides CX because none of the Mersenne primes
7 mod 8 divides it. Hence the base of X divides 2^a+1 and cannot
be 7 mod 8 (2 has odd order at such primes). Thus v₂(X+1)≤2.
Only finitely many P occur for bounded a and X is determined by
the abundance equation once a,P are fixed.

The odd part of X+1 divides CP by the product formula. Every prime
of P not dividing H divides X+1. Consequently X+1=UP with U from
a finite set of positive rationals. Substituting into

    (2^a+1) H (X+1) 2^S = 2^(a+1) C X P

gives X=V(2^a+1), V=HU/(2^(c+1) C), and therefore

    P = A 2^S + B,    A=V 2^c/U,    B=(V+1)/U.

It remains to prove the following standalone assertion.

## Sparse product lemma

For fixed positive rationals A,B only finitely many finite sets I of
odd primes satisfy the displayed equation. Primality of 2^t−1 is
unnecessary for this lemma.

Suppose otherwise and take pairs of solutions with S<S' and S tending
to infinity. Let t be the first differing index. The set containing t
has the smaller normalised product P/2^S, because all larger odd
indices together lose at most Σ_{j≥1}2^(−t−2j)=2^(−t)/3.
Thus t belongs to the second set. The common initial product after
normalisation is at least A. Comparing the difference gives

    (2A/3) 2^(−t) ≤ B(2^(−S)−2^(−S')) < B 2^(−S).

Hence t≥S−O(1). If the first set contains any index beyond t,
the sum of its earlier indices is bounded. Along a subsequence
these earlier indices are fixed and its tail product tends to one.
The fixed normalised initial product must then be A, impossible
since even the full normalised product is strictly above A.
Thus eventually the second set extends the first.

Write E for the extra indices, L=S'−S and Q=∏_{u in E}(2^u−1).
We have min E=t and

    Q−1 = A 2^S (2^L−1)/(A 2^S+B).

Its 2-adic valuation is S+v₂(A/B) for large S. Therefore E has
even cardinality by reduction modulo four. Expanding Q as
∏(1−2^u), the unique smallest index gives v₂(Q−1)=t.
Set R=(A/B) 2^(S−t), a fixed positive rational of valuation zero.
Then

    Σ_{u in E} 2^(u−t) ≡ (1−Q)/2^t
                      = R(1−2^L)/(1+R 2^t) ≡ R mod 2^t.

So each one bit at position j<t of the 2-adic expansion of R
requires t+j prime. If R is not an integer these bits contain
an infinite arithmetic progression of ones. Indeed for R=m/d
with d odd, successive numerators evolve by m ↦ (m−bd)/2,
where b is the parity bit. They stay bounded and eventually
cycle, and an eventually zero expansion represents an integer.
For a progression j₀+kh choose a prime l not dividing h. Among
its first l positions one makes t+j divisible by l, impossible
for sufficiently large t. Thus R is a positive odd integer.

Finally the normalised tail has loss at least 2^(−t), whereas

    1−Q/2^L = (1−2^(−L))/(1+R 2^t) < 2^(−t).

This contradiction proves finiteness. The argument does not bound
a single isolated large solution effectively. It leaves open
families with two or more varying non-Mersenne rows.
