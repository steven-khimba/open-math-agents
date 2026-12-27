# A size bound and odd divisors forced by a zero

Use the notation of [Power135](Power135.md). Write C for the first
core, P and F for the upper and lower interiors, D=C∪P and E=D∪F.
By [Factor134](Factor134.md) it suffices to consider the first mark
and this smallest second core D. Put

    a=ν₂(n),  u=ν₂(K)≥2,  v=ν₂(A₀)≥|F|≥1,  β=a+1−u−v,
    Δ=V(F)−U(F)=A₀ Y−X J₀,   B=V(P)−U(P).

The binary output from odd rows outside E is exactly 2^β. Thus β=0
precisely when E covers every odd row. Use reduced cut products here,
including for B, which may differ from an unreduced path offset.

## Size

A zero of the nested evaluation requires

    n > (3Y/2) 2^(a+β) K^j ≥ (9/2) 2^(3a−β),     j=k−1.

In particular, for full coverage a zero requires n > (9/2) 8^a.
For n ≤ 8^a any zero would require β≥3.

Indeed ν₂(j)=v by Factor134, since internal odd cancellations do
not affect v. Put h=gcd(g,Z^j). By Power135, g divides Δ and

    U(P) A₀ = Y A₀ Z^j/h > Z^j > K^j,

using h≤g≤Δ<A₀Y and Z=N+KΔ/g. The product of prime power blocks
in C is at least three, and in P at least U(P). The remaining odd
rows, including F, have successor product at least A₀Y 2^β and
abundance at most 2^(a+1)/(2^a+1)<2. Multiplying the resulting
bounds and the binary block gives the first inequality. For the
second use Y≥3 and u 2^v≥2(u+v−1). This last inequality is equality
at v=1 and its left side increases by at least two at each step.

## Odd divisors

Substitute U(P)=Y Z^j/h and Z=Yr/g in equation (2) of Power135.
Using Z−N=KΔ/g gives

    B A₀ = N (Δ/h) (Z^j−N^j)/(Z−N) > N (Δ/g) Z^(j−1).

Since 2^v divides j, each of the v integers

    f_i=(Z^(2^i)+N^(2^i))/2,    0≤i<v,

divides B times the odd part of A₀. Indeed Z and N agree modulo
four, so these factors are odd and greater than one. Their product
divides the same integer by repeated difference of squares. Every
prime ℓ dividing f_i gives Z/N of order exactly 2^(i+1) modulo ℓ,
so ℓ≡1 modulo 2^(i+1) and the factors are pairwise coprime.

Consequently the number of distinct prime divisors of B plus the
number of distinct odd targets paid by F outside E must be at least
v. For a single upper row B=1. In that case F must pay at least
v≥|F| distinct odd targets outside E, making a zero impossible
under full coverage, regardless of n.

## Replay and scope

Run `python3 check_global136.py` with SymPy. The [log](global136.log)
covers 624 equal-valuation pairs in the supplied large example.
Using j=2^v in the monotone lower bounds excludes 594 by the n bound
and all 624 by the geometric size bound. The odd factor product
also excludes all 624 independently. Twelve pairs have full coverage.
The general arguments above are informal. Nonvanishing for these
cuts alone gives no proof of finiteness for Erdős 1052.
