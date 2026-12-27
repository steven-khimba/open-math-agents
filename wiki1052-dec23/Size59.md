# A deterministic size gap from chains of prime divisors

Put m=ω(n), L=log m and h=log L with natural logarithms. Write
B for the reduced denominator of σ*(n)/n. For any fixed integer
e≥2 suppose every repeated odd prime has exponent at least e.
Put α=1−1/e. If the odd part is squarefree take α=1.

**Proposed theorem.** As m tends to infinity, uniformly in n,

    log n + α log B ≥ m log m + (√α−o(1)) m √(Lh).               (1)

For unitary perfect numbers B=1. The constant is 1/√2 in general,
√(2/3) without exact odd squares and 1 for squarefree odd part.
Thus an entire range of nearly minimal sizes is excluded even
when VH is unbounded. The estimate does not give finiteness.
This written argument adapts [ChainCount58](ChainCount58.md)
without its probabilistic assumptions or any abc input.

## How many paths can start?

Put Y=m/L², l=log Y and let P be **all** primes p>Y occurring to
exponent one in n. Put M=|P|, and write

    A=Σ_{p∈P} log(p/Y),      H=Σ_{q|n, q∉P} log X_q,

where X_q is the exact prime power of n at q. Draw p→q within P
if q divides p+1. Every such q is smaller than p since p+1 is
even. Keep one incoming arrow wherever possible, then keep one
outgoing arrow wherever possible. This gives disjoint decreasing
paths including isolated vertices. Write b for their number.

Let D sum log(p/Y) over p with at least two outgoing arrows before
the second pruning. Each arrow discarded at that second stage
costs at least l in the log of a successor, and one retained arrow
at the same p already costs l. Each start either lost its incoming
arrow in this second stage, is supplied by a block outside P, or
has no supplier at all and hence divides B. The total log of the
abundance factors is ≤log(m+1), by comparison with the telescoping
product ∏_{j=1}^m(1+1/j). Therefore

    b l ≤ H + D + log B + log(m+1).                             (2)

Outside P the at most Y small primes cost at most Y l in baseline
terms and every other outside block has log X_q≥e l. Consequently

    log n−m l ≥ A + α H − Y l.                                  (3)

It suffices to argue along sequences with log n + α log B ≤ mL
+ O(m√(Lh)), since any violation gives such a sequence. Thus
A+H+log B=O(m√(Lh)), M=m−o(m) and b=O(m√(h/L)). Indeed m−M≤Y+H/(2l) by counting the large repeated blocks. Branching
vertices counted in D have log(p/Y)≥l−o(1) and number o(m).
We reserve their entire cost D for (2).

## A uniform sieve for one path

Fix positive constants ε<1/2, u<v. For every integer
u√(L/h)≤k≤v√(L/h), define

    Z_k = Y exp((1/2−ε) k h).

There are at most m exp(−ε k h/2) primes p₀≤Z_k admitting a chain

    p₀>p₁>...>p_k>Y,     p_i+1=d_i p_{i+1},     d_i≥2,           (4)

all p_i prime. This is a population bound, independent of n.

Indeed the product D'=∏d_i is at most R=2Z_k/Y by telescoping
and (1+1/Y)^k<2. Write p_i=P_i(t) by P_k=t, P_i=d_i P_{i+1}−1.
Then t≤2Z_k/D'. These linear forms have positive slopes ≤R
and absolute constant terms below their slopes. Any two are
nonproportional because P_i=a P_j−b with a≥2 and 1≤b<a
for i<j. The product of all slopes and absolute pairwise
determinants is a positive integer of log O(k² log R)=O(L²).

Sieve with primes in

    W=L^5 < p ≤ V=exp(√L/h²),

excluding divisors of that integer. The omitted primes have
reciprocal sum O(L²/W). For every remaining prime exactly k+1
classes are forbidden. By the reciprocal prime sum estimate,

    μ=(k+1) Σ 1/p = (1/2+o(1)) k h,

uniformly since log log V=h/2−2 log h and log log W=O(log h).
All the primes in (4) exceed V. Upper Bonferroni truncation
at an even J between 20μ and 20μ+2 bounds the number of t by

    (4Z_k/D') exp(−μ) + (J+1)((k+1)V)^J.

Indeed the main-term truncation error in density is bounded by
Σ_{j>J} μ^j/j! ≤ exp(−μ), and for each squarefree product of
j primes the Chinese remainder theorem costs at most (k+1)^j
in rounding. The second term is exp(o(L)) since J=O(√(Lh)).

For the summation over tuples a harmonic bound (1+log R)^k
would lose too much. Instead take σ=1/h. Then

    Σ_{∏d_i≤R} 1/∏d_i ≤ R^σ (Σ_{d≥2} d^(−1−σ))^k
                        ≤ R^σ h^k = exp(o(kh)).

Thus the tuple count is at most R exp(o(kh))=exp(o(L)).
The total main term is Y exp((−ε+o(1))kh) and the errors are
exp(o(L)). This proves the claimed sieve bound.

## Counting every suffix

Set t=√(L/h) and v=2√α. At least M−kb vertices have at least
k arrows left on their path, since at most k are lost per path.
Exclude the o(m) vertices charged in D from the count of starts only, retaining them as internal vertices. By (4), for each integer
ut≤k≤vt, at least m−kb−o(m) of the remaining vertices have
log(p/Y)>(1/2−ε) k h, uniformly. Sum this count over k and
multiply by (1/2−ε)h. Each retained vertex contributes at most
its log(p/Y), yielding

    A−D ≥ (1/2−ε)h ((v−u)mt − b v²t²/2 − o(mt)).

Adding α times (2) to this lower bound and applying (3) gives

    log n + α log B − mL
      ≥ (1/2−ε)(v−u)m√(Lh) + (α−v²/4)b L − o(m√(Lh)).

Here m(L−l)=2mh and b(L−l) are lower order. The coefficient of
b L vanishes. Taking u and ε arbitrarily small proves (1).

## Saving the binary block separately

For unitary perfect n, write a=ν₂(n) and s=ω(2^a+1). The argument
also gives the stronger statement for each fixed 0<β≤α,

    log(n/2^a) + β min(a log 2, s L)
       ≥ mL + (√β−o(1))m√(Lh).                                  (5)

Indeed remove the binary log height a log 2 from H, writing H'
for what remains. At most s starts can come from the binary
block, and their total baseline cost is also ≤log(2^a+1).
Thus (2) holds with H' in place of H and min(a log 2,s L) in
place of log B, allowing the same log(m+1) for abundance errors.
In (3) remove the binary height from both the total and H, keeping
the small-prime allowance Y l. The near-equality reduction now
bounds A+H'+min(a log 2,s L) by O(m√(Lh)), and m−M≤Y+H'/(2l).
Use β in place of α throughout the path estimate.

For instance β=1/2 saves at least half the binary height even
without knowing s. If s=o(m√(h/L)), the entire binary height can
be retained to the stated precision by taking β=α.

[Finite checks](check_size59.py) exercise the path partition and
(2)–(3) with α=1/2 at three integer thresholds, for solutions and
arbitrary integers. The [output](check_size59.log) checks the finite
accounting only.
