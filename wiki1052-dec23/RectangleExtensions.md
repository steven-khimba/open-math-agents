# How many destinations can be ignored?

Use the notation and input of [LayerRectangles](LayerRectangles.md).
All logarithms are binary. We give three consequences of the same
proof. The first two concern transfers to odd stops outside S. The
last one trades the size of further transfers against the number
of primes supporting them.

## 1. A growing set at no extra cost

In (1) of LayerRectangles allow |S| to vary, still imposing
P log(3+E)≤h^C, where P=∏_{q in S} log q, h=log H, C≥1 fixed.
Then (1) holds with c=1 whenever all primes of u are ≤h^(C'+4)
and c=1/2 otherwise, with C'=100(C+1). The grouped count holds too.

Indeed r=|S|≤2C log h since log 3>√2. In (4) of that note,
[Matveev's displayed constant](https://journals.pnu.edu.ua/index.php/cmp/article/download/5365/8205/24672#page=3)
with at most r+2 bases is bounded by an absolute multiple of
30^(r+2)(r+2)^4.5. Natural log heights for primes are at most
their binary logs and using 1 for the binary base suffices. Exponent
bounds for the product over corners increase by a factor depending
only on the fixed dimension s. Thus the exponent in (4) is at most
O_{C,s}(h^(C') (1+Y)). Run the proof
with C' throughout. In the terminal argument the factor depending
on r is at most (1−1/√2)^(−r−1) times an absolute constant by
geometric summation. The count of exponent tuples is
2^O_C((log h)^2)=H^o(1). The remaining constants in the proof
of (1) require no fixed bound on r. This extension makes no
assertion about the size dependence in the older cut estimate.

For instance if log(3+E)≤h^C, ignore any set of odd stops up to
floor(log h / log log h), including the starting odd prime if in
this range. Even ignoring every such prime costs at most h in P
by log P≤floor(log h/log log h) log log h. One may also include
the starting prime separately if log p≤h^C, increasing the fixed
exponent in the hypothesis. Thus in this regime transfers to
primes that grow with H are compulsory.

## 2. A much larger range of exponents

Return to fixed r and P≤h^C. Allow D=log(3+E)=H^o(1).
Then (1) holds with coefficient at least 1/2, including the
count of groups. It suffices to treat D>h^4, since otherwise
one may take C+4 in the original result. In this range if every
prime of u is at most Z=h^(C+4)D², the coefficient is one.

Use the original regrouping at Z. If there is a prime above Z,
every g exceeds Z after the regrouping. Otherwise we show that
only o(H) indices have g≤Z. Suppose ≫H indices did. As in the
original proof Z·2^ω(u)≫H implies ω(u)≥h/2, and T=O(H)
follows from the parity argument. Thus a positive fraction of
all divisors d of u have g≤Z. In particular k≤Z. At each prime
l^α exactly dividing u this fraction is bounded above by

    (2+log Z/log l)/(1+α),

since the contribution from l to d/rad(d) is l^max(ν_l(d)−1,0).
So α log l=O(log Z) uniformly, using l≤Z. As ω(u)=O(h),
we obtain D=O_C(h log Z+log h), since log p≤h^C for odd p.
But log Z=(C+4)log h+2 log D, impossible for D>h^4 as h grows.

At g>Z the correction factor is at most e, hence its log is
at most D. For v≤H^(1−η), Matveev gives a gap of at least
2^(−O_r(h^C D²)) from one. The error from f is negligible.
In the terminal argument we may therefore take W=Z=H^o(1);
the count of small v layers is still o(H). The two extensions
above are stated separately.

## 3. Arbitrary additional primes if the total cost is controlled

Under the original hypotheses let A≥1 be fixed. Take any further
set B of at most h^(A+o(1)) odd primes outside S. Their sizes
are unrestricted and the choice may depend on n. Write V_B for
the part of V on B and V_out=V/V_B. Then

    log V_out + (1−1/A) log V_B ≥ (c−o(1)) H log H               (5)

when A>1. For A=1 the same conclusion with coefficient zero
holds provided log V=O(H log H). In particular if the whole
remaining transfer is supported on h^(1+o(1)) arbitrary primes,
then log V/(H log H) tends to infinity. More generally if
log V≤K H log H for fixed K>c and c constant along the sequence,
then the number of prime divisors of V is at least

    h^(K/(K−c)−o(1)).

Proof. Fix σ with 1−1/A<σ<1. For each layer give its outside
part v_out weight one in log and its B part v_B weight σ.
The preceding proof that there are o(H) tiny layers holds verbatim
under v≤H^(1/σ) since the rational height still costs O_σ(h+log g).
The non-tiny layers under that bound have a terminal as before.
Suppose v_out v_B^σ≤H^(1−η). The terminal cofactor y|v satisfies
the same restriction. The number of possible y is at most

    H^(1−η) ∏_{q in B}(1−q^(−σ))^(−1) = H^(1−η+o(1)).

Indeed for each B-supported factor count the other integer
trivially. The log of the Euler product is O_σ(1+|B|^(1−σ))
by comparison with consecutive integers, which is o(h).
Multiplying by the H^o(1) possible exponent tuples gives o(H)
such layers. Sum the remaining costs and send η to zero.
For A>1 one can restrict to log V_B=O_A(H log H), since larger
values already suffice in (5) with the desired positive coefficient.
In the case A=1 the assumed bound does this. Now send σ down to
1−1/A. If all prime factors lie in B, (5) requires K(1−1/A)≥c,
giving the final assertion by taking any smaller fixed A.

These bounds allow very large transfers on a few new primes
and do not control exponents with few odd divisors.
