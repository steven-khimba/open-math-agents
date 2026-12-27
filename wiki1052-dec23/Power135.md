# A power condition on every incoming payment of the upper path

This is a finite necessary condition for a zero in [Factor134](Factor134.md).
It does not assume entropy equality. In the case of coprime cut defects
the inputs to the upper path from outside both paths must form a
prescribed perfect power. A common defect divisor requires a correction,
which can occur even for the known examples.

## The condition

Only the first mark and smallest second core can give a zero. Use
P for the interior of the upper path, F for that of the lower path,
D for the union of the first core with P, and E for D together with F.
For a set of odd rows S write

    a(S) = product of (X+1)/X over S = V(S)/U(S).

Here V and U are the physical outgoing and incoming products after
internal cancellation. The fraction is reduced because their target
primes lie outside and inside S respectively. The binary target lies
outside every set considered. Put

    R=V(D)−U(D),   r=V(E)−U(E),   g=gcd(R,r),
    N/Z=(a(D)−1)/(a(E)−1)     in lowest terms.

Let Y be the product of all payments from F into D, including the
marked return y. Let J₀ be the payments into F from outside E.
Then a zero at degree k requires all of the following.

1. Every payment from F to D lands in P. In particular there is no
   payment from the lower path interior to the original core.
2. With j=k−1, the product of the payments entering P from outside
   both P and F, including binary source payments, equals

       U(P)/Y = Zʲ / gcd(g,Zʲ).                              (1)

   Here Z=Y r/g and j is positive and even. In fact j is a multiple
   of 2 to the power of the number of lower interior rows by Factor134.
3. J₀ divides V(P)−U(P).

Thus Yᵏ divides U(P) even when cancellation is present. If g and Z
are coprime, every prime valuation in (1) is a multiple of j. In
general only primes dividing both g and Z can break this pattern.
For example a necessary size test at **every** possible degree is

    U(P) ≥ Y Z² / gcd(g,Z²).

The right side of (1) is strictly increasing with j because Y>1
is coprime to g. For an exact degree test use any prime p dividing Y.
Then j must equal ν_p(U(P)/Y)/ν_p(Z). This tests the entire input
column after internal cancellation.

## Proof by reduced abundances

Use X for the product from D into F, H for the input to D from
outside E, K for the output of D to outside E and A₀ for the output
of F to outside E. Then

    a(D)=K X/(H Y),    a(F)=A₀ Y/(J₀ X),    a(E)=K A₀/(H J₀).

In particular R=K X−H Y and r=K A₀−H J₀. Cancelling the ratio
of excesses gives N=J₀ R/g and Z=Y r/g. Indeed J₀ is coprime
to Y and r, while Y is coprime to R. Also

    Z−N=K (A₀ Y−X J₀)/g.

The quotient on the right after K is integral since K is coprime
to g. When F consists of one row the gap A₀ Y−X J₀ is one,
so no common defect factor is possible.

Write δ=a(P)−1 and ρ=N/Z. In the notation of Factor134,
δ=B/Q, ρ=c/(b y) and a(E)/(a(E)−1)=L A/b. Rewriting the
first-mark identity there gives

    Eₖ/(d bᵏ) = t Q a(E)/(a(E)−1) · (δ−δₖ),
    δₖ = (a(D)−1)/a(E) · (1−ρʲ)
       = r N (Zʲ−Nʲ) / [V(E) Zᵏ].                         (2)

This form uses reduced products. The defect r need not equal
the path expansion defect b before internal cancellation.

For k≥2 the numerator N(Zʲ−Nʲ) is coprime to Z. So is V(E),
since Z=Y r/g and Y has targets inside E. Therefore the part
of the reduced denominator of δₖ supported on primes of Z is
exactly

    Zᵏ / gcd(r,Zᵏ) = Y Zʲ / gcd(g,Zʲ).

Any other denominator factor divides V(E). If δ=δₖ the reduced
denominator is U(P), coprime to V(E), so no other factor remains.
Every prime dividing Y must therefore be in P. This proves the
first two assertions. For the third, J₀ divides N and is coprime
to V(E) Z. Thus it survives in the reduced numerator in (2).
That numerator must equal V(P)−U(P).

## Replay

Run `python3 check_power135.py` with SymPy. The [log](power135.log)
uses the same 624 equal-valuation pairs as Nested133. The program
checks (2) at degrees 1 through 12 and the denominator reduction
at all 6,864 tested degrees above one.

* The size test rules out every degree for all 624 pairs. The
  weaker test U(P)≥Y³ alone eliminates none of them.
* There are 592 coprime-defect pairs and 612 pairs with gcd(g,Z)=1.
  The other 12 give 132 actual cancellations in the trial denominators.
  These are not zero evaluations. They show why omitting the gcd
  in the denominator calculation would be incorrect.

This provides an independent obstruction to zero on the sample,
not a new exclusion of any unitary perfect number. A finite bound
for general candidates would still require an argument forcing an
incompatible size or divisibility constraint on their cuts.
