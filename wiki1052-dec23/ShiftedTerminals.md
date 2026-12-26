# Counting whole groups by shifted products

This proves the whole-group estimate used in [TerminalCost](TerminalCost.md).
Use its (3) and Section 2, restricting attention to groups with J=1.
Write e=1/100000, d=1/25 and Y=H^(1+d). We prove that

    #{groups with J=1 and O≤H^(2+e)} = o(H).

This is asymptotic. The small saving in a counting exponent gives
no useful numerical threshold here. Use binary logs.

## 1. Finding the small terminals

Discard the at most H^(1−e) groups with A−1>H^(−1+e) and at most
two containing a power of 3 or 5. Restrict to O≤H^(2+e). By (3)
the ratio R=2^t O is close to 1, so t≤0. Write N=2^(−t). Since
R≠1, |R−1|≥1/N≥1/(2O). The error |Λ−1|≤2H^(−4) is smaller,
so A≥1 forces O>N and A−1≫1/O. In particular there are vertices.

The terminal path bound (4) at B=H^4 shows that some terminal
L=2^b u−1 is at most B. Otherwise ln A≪log H/B, which is too
small. Its odd part u of L+1 divides O. The terminals in different
groups are distinct. Hence any fixed O occurs in at most
O(log H) τ(O)=H^o(1) groups. For the last bound, at sufficiently
large primes p one has j+1≤2^j≤p^(ηj) for any fixed η>0. At each
of the finitely many smaller primes the ratio (j+1)/p^(ηj) is
bounded independently of j. Multiply and let η decrease to zero.

There are O(log H) choices for N. Since O−N≪O H^(−1+e), the groups
with O<H^(2−4e) number at most H^(1−3e+o(1)). Discard these.
If every terminal exceeds Y, (4) now gives A−1≪log H/Y. Thus
O−N≪H^(1−d+e) log H, allowing only H^(1−d+e+o(1)) such groups
by the same multiplicity bound. Discard these too.

Finally terminals ≤Y with u<H^(1−e) occur in at most
O(H^(1−e) log H) groups by counting pairs (b,u). Discard those
groups. There are now either one or two terminals ≤Y since the
product of their u's divides O and 3(1−e)>2+e.

## 2. Exact cancellation on the chains

All vertices X satisfy X≥H^(1−e) by 1/X≤A−1. Every child is
smaller than its parent since its entire odd prime power divides
the parent's successor. The vertices ≤Y therefore contain all
their descendants. A vertex with two children is at least
2H^(2−2e)−1>Y. Thus these small vertices form one or two disjoint
chains. Starting at a terminal write

    X₀=2^b u−1,      Xᵢ=2^tᵢ mᵢ Xᵢ₋₁−1,     tᵢ≥1, mᵢ odd,
    P₀=1,   Pᵢ=∏_{j=1}^i 2^tⱼ mⱼ,    l=∏_{j=1}^s mⱼ,
    γ=2^(−b) Σ_{i=0}^s 1/Pᵢ,

where Xₛ is the last vertex on the chain at most Y. The sequence
of pairs (tᵢ,mᵢ) will be called its word. The empty word is allowed.
We have 0<γ≤1, and the product of ul over these chains divides O.
Applying the [finite telescoping identity](../erdos1052-research/research/erdos1052/erdos1052-one-terminal-chain.md#infinite-unary-prime-chains-have-irrational-abundance)
and dividing the recurrence by Pᵢ gives

    Xₛ = 2^b Pₛ (u−γ),       Pₛ≤2Y/u≤2H^(d+e)=Z,
    ∏_{i=0}^s Xᵢ/(Xᵢ+1) = Xₛ/(2^b u Pₛ) = 1−γ/u.

The reciprocal sum over all vertices above Y is ≪log H/Y by
Section 2 of TerminalCost. Since N/O=Λ/A and each factor of 1/A
is between 0 and 1, omitting those rows and replacing Λ by 1
changes N/O by ≪log H/Y. Take E=C H^(1−d+e) log H for a sufficiently
large absolute C. We have two alternatives.

* One chain. Write O=uk. Then l divides k and
  |(u−γ)k−N|≤E.
* Two chains. Write O=uwk, with terminal odd parts u,w. Then
  l₁l₂ divides k, k≤H^(3e) and
  |(u−γ₁)(w−γ₂)−N/k|≤E/k.

In the first case H^.95≤k≤H^1.01, since k≥H^(2−4e)/Y and
k≤H^(1+2e). In the second H^.95≤w≤H^1.01 by w≥H^(1−e) and
w≤O/u. Both N and N/k in their respective cases lie between
H^1.99 and H^2.01. No upper bound H^1.01 on u is required.
For fixed b, u identifies at most one group through X₀.

## 3. Integer points near a shifted hyperbola

Fix 0≤α,β≤1, H^1.99≤M≤H^2.01 and an integer 1≤l≤H^.05.
The number of integer pairs u,v satisfying

    H^.95≤v≤H^1.01,    l divides v,    |(u−α)(v−β)−M|≤E

is ≪ E log H/l + H^.8, uniformly in these choices.

On a dyadic interval V≤v<2V starting at V≥H^.95, put v=ln
(the product of l and n). The interval for u has radius at most
2E/V about f(n)=α+M/(ln−β). If V≤8E, counting directly gives
≪(V/l)(1+E/V)≪E/l pairs. Otherwise there is at most one u per n.
Take L=floor(V/(4E))≥2. The normalised Fejér kernel

    |Σ_{j=0}^{L−1} exp(2πijx)|²/L²

is at least 4/π² within distance 1/(2L) of an integer by the
sine formula. This covers distance 2E/V. Its Fourier coefficients
are nonnegative, sum to 1, and have constant term 1/L. The constant
term contributes ≪E/l. For 1≤r<L≪H^.1 the second derivative of
r f is comparable to λ=r M l²/V³, with

    H^(−1.05) ≤ λ ≤ H^(−.63).

The [van der Corput second derivative estimate, Theorem 2.1.6](https://spectrum.library.concordia.ca/id/eprint/978881/4/ChicheLapierre_MSc_F2014.pdf#page=36)
bounds the corresponding exponential sum by

    O((V/l)√λ + 1/√λ) ≪ H^.71.

Indeed, on an interval of length T with second derivative comparable
to λ>0, the first derivative crosses O(1+Tλ) unit intervals.
Where it is within √λ of an integer the total number of integer
arguments is O((1+Tλ)/√λ). On each remaining interval the consecutive
phase differences Δ stay monotonically between consecutive integers
at distance at least √λ from both, dropping an endpoint if necessary.
Telescope consecutive exponential differences multiplied by
1/(exp(2πiΔ)−1). This multiplier has constant real part and monotone
imaginary part of size O(1/√λ) by the cotangent formula. Summation
by parts therefore costs O(1/√λ) per interval. This proves the
estimate here. Summing with the Fourier weights and then across
O(log H) intervals proves the claimed count.

## 4. How many words are possible?

We use the restrictions on small prime divisors from the earlier
[one-terminal chain argument](../erdos1052-research/research/erdos1052/erdos1052-one-terminal-chain.md).
The vertices are coprime to 15. For each fixed starting residue
modulo 15 the subsequent residues are determined by the word.
Summing over the finitely many starting residues costs a constant.

**One chain.** The total weight Pₛ^(−.99)/l over all admissible
words of arbitrary length is bounded. In fact if 3 does not divide
mᵢ, only one parity of tᵢ avoids a multiple of 3 at the next vertex.
Otherwise both parities are allowed. Put x=101/200>2^(−.99) and
B=Σ_{m odd} m^(−1.99). Integral comparison with spacing two gives

    B≤1+3^(−1.99)(1+3/(2·.99)) < 4/3.

The fraction of B coming from multiples of 3 is 3^(−1.99)<1/8.
The sum of extension weights at every state is at most

    (4/3) [x/(1−x²) + (x/(1−x)−x/(1−x²))/8] < 1.

A geometric sum proves the assertion. Consequently among words
with Pₛ≤Z, the sum of 1/l is ≪Z^.99 and the count is ≪Z^1.99.

**Two chains.** For one word the total weight

    (2^Σtᵢ)^(−.48) l^(−8)

summed over all lengths is also bounded. First take a run of
mᵢ=1. After its first step the residue modulo 3 is 1, so subsequent
tᵢ are odd. For tᵢ congruent to 1 or 3 modulo 4 the next residues
modulo 5 from states 1,2,3,4 are respectively (1,2), (3,0),
(0,3), (2,1). A zero is forbidden. With x=18/25>2^(−.48) set
a=x/(1−x⁴), b'=a x² for the two sums of step weights. The sums
including the empty continuation are bounded by

    f₃=1/(1−b'),   f₂=1+a f₃,   f₁=(1+b'f₂)/(1−a),
    f₄=1+a f₂+b'f₁.

These follow by induction on the allowed length, since a,b'<1.
The maximum is less than 165. Allowing an unrestricted first step
makes the run bound 1+165x/(1−x)<500. Steps with mᵢ≥3 have total
weight at most

    x/(1−x) · 3^(−8)(1+3/7) < 1/500

by integral comparison, even ignoring residue restrictions. Thus
arbitrarily many such steps separated by runs, allowing empty runs,
give a convergent geometric sum. For two words with each Pₛ≤Z and
l₁l₂≤k the product of their weights is at least Z^(−.96) k^(−8).
There are therefore ≪Z^.96 k^8 pairs.

## 5. Combining the estimates

The choices of N and of the terminal exponents b cost logarithmic
factors only. For one chain apply Section 3 with v=k, α=γ, β=0,
M=N and the word's l. Summing gives at most

    H^(1−d+e+.99(d+e)+o(1)) + H^(.8+1.99(d+e)+o(1))

groups. For two chains use v=w, α=γ₁, β=γ₂, M=N/k and l=1.
We may enlarge E/k to E. Sum over k≤H^(3e) and the word pairs.
Since Σ k^8≪H^(27e), the count is at most

    H^(1−d+e+.96(d+e)+27e+o(1)).

The three leading exponents are .9996199, .8796199 and .9986896.
All are below 1. Together with the discarded groups this proves
the assertion. The [Lean file](TerminalCost.lean) checks local
identities, rational weight bounds and the exponent inequalities.
The counting proof and its application are on paper.
