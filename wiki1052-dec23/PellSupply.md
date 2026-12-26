# Disjoint paths from escaping abundance, with no restriction on the least split prime

Let n be unitary perfect, e_p=v_p(n), X_p=p^e_p, and

    A(T) = ∑_{odd p dividing n, X_p ≥ T} log(1+1/X_p).

Use natural logs. A simple prime has e_p=1. A path p → q → r here has distinct odd prime vertices, with p simple, q dividing p+1 and r dividing X_q+1. Disjoint paths use no common vertices, even in different positions.

**Result.** For each fixed δ>0 there is c>0 such that, if T is sufficiently large and A(T)≥δ, a single band [X,2X) with X≥T contains starting primes of at least c log T disjoint paths. For every path we can require

    T^c ≤ q ≤ X^κ,   e_q ≥ X^(1−2κ),   r ≥ c log T log log T,

where κ>0 can be taken arbitrarily small and fixed (c may depend on κ). Each q receives payments from at least X^(1−2κ) distinct simple primes in that band. No abc inequality, condition on a=v₂(n), or exclusion of small split primes is needed. This is a lower bound on the number of paths, not a proof of finiteness.

A stronger result at the end applies when the least split prime grows. It removes the growth condition on a in the path count from [Capacity](Capacity.md), and trades the abc-based size of the final primes for many more paths.

## Parity labels and negative Pell descent

For an odd q dividing n put f_q=e_q if e_q is even, and f_q=1 otherwise. Let D_q be the squarefree part of q^f_q+1, the unique squarefree D with q^f_q+1=D y². Every odd prime of D_q is an actual recipient because e_q/f_q is odd. With odd e_q the label only uses q+1, so it need not give the actual payment parities.

When e_q is even we have x²+1=D_q y² with x=q^(e_q/2). **Two distinct bases cannot have the same label D>2.** Here is an elementary proof. For positive solutions (x,y),(z,w) with x<z and the same D>2 put

    R = z+2x(xz−Dyw),   S = (2x²+1)w−2xyz.

Then R²+1=DS² by expansion. We have xw<zy by squaring and xz<Dyw. The latter shows R<z, and the former gives R+z=2Dy(zy−xw)>0. Neither R nor S can vanish. Thus (|R|,|S|) replaces the larger solution, lowering the sum of first coordinates and preserving their gcd since R ≡ z modulo x. The descent ends at equal first coordinates greater than one. The original first coordinates therefore cannot be powers of distinct primes. [Lean](PellSupply.lean) proves this descent, the common divisor and distinct-base claims, and the local obstruction to D=2 at q ≡ 3 or 5 modulo 8. [Axiom report](PellSupply.log).

## The exceptional label 2 has bounded reciprocal mass

If x²+1=2y² with x=q^i, then x=A_m for some odd m, where A_m is the integer part in the expansion (1+√2)^m=A_m+B_m√2. Indeed multiplying x+y√2 by 3−2√2 changes the coordinates to 3x−4y,3y−2x. For x≥3 these are positive with first coordinate smaller, by 2y²=x²+1, and the descent ends at (1,1).

Choose any prime j dividing m (m>1). The integer A_j>1 divides A_m by factoring the sum of the odd powers of 1±√2, so A_j is itself a power of q. Also 2 is a square modulo q by the initial equation. In the field modulo q take a square root u of 2. The ratio (1+u)/(1−u) has j-th power −1 by A_j ≡ 0, and is not −1 since q is odd. Hence its order is 2j, and 2j divides q−1.

In [Y,2Y) the possible j≤Y/log³Y give at most Y/log³Y bases since each A_j gives at most one. For larger j write q=bj+1 with even b≤2 log³Y. The [prime-pair upper sieve](WindowLoss.md#large-factors-of-a-shifted-prime) gives O(Y/(φ(b)log²Y)+√Y) pairs at each b. Changing the sign of the constant term changes the forbidden residue, not its count. Summing gives O(Y log log Y/log²Y) possibilities in the band, which have summable reciprocal mass across doubling bands. No classification of perfect powers in the associated Pell sequence is being assumed.

## A uniform bound from a set of b allowed recipients

Let R be any b odd primes. Call q restricted if every odd factor of D_q belongs to R. For Y≥3 the reciprocal sum of restricted bases ≥Y is at most

    O(1) + O(2^b / √Y).                                          (1)

There are at most 2^(b+1) labels including the optional factor 2. For even exponents, D=1 is impossible, D=2 was handled above and each other label costs at most 1/Y. For odd exponents and fixed D we have q=Dy²−1. Summing 2/(Dy²) over y≥√(Y/D) gives O(1/√Y) uniformly in D, including D>Y.

## From labels to a whole-tail bound

Fix κ<1/8 sufficiently small for the [two-residue sieve](../uniform1052/Suppliers.md#a-uniform-sieve). Fix Y≥3 and a finite set R₀ of b₀ allowed exceptions among final primes. In each band X=T·2^j take a maximum disjoint family of paths with

* p simple in [X,2X),
* Y≤q≤X^κ with at least X^(1−2κ) simple suppliers in that band,
* r an odd factor of D_q outside R₀.

Let b be the maximum size over the bands. Then uniformly

    A(T) ≪_κ (1 + log Y + b₀ + b)/log T.                          (2)

To see this we may assume b<log T. In a given band add the vertices of the chosen paths to R₀ to form R of size ≤b₀+3b. For every eligible q outside the path vertices all its odd label factors belong to R. Otherwise choose a new p avoiding the ≤3b used vertices and the proposed r, possible since X^(1−2κ)>3b+1 for large T. This contradicts maximality. Thus by (1), above

    Y' = max(Y, exp(4(b₀+3b+1)))

the eligible primes have reciprocal sum O(1), including the at most 3b used middle vertices. All other q in [Y',X^κ] cost at most X^(1−κ) simple suppliers in total, by discarding their suppliers.

Sieve the remaining p for primality and additionally forbid −1 at those other primes. Relative to the single-residue sieve this costs at most a constant times log Y'/log X by Mertens and the O(1) reciprocal exception. This upper estimate still holds for an empty interval. The band therefore costs

    O_κ(log Y'/log² X + X^−κ)

in reciprocal mass. Sum over j≥0 and add O(T^−1/2) for full powers with exponent ≥2 to obtain (2). Take Y=T^c and R₀ the odd primes below c log T log log T. The prime number theorem gives b₀≤2c log T eventually. Choosing c sufficiently small in terms of δ and κ proves the result.

## Stronger application when the least split prime P grows

Let L=log P, K=2^floor(L^0.25). The [cumulative estimate](Cumulative.md) gives a band with t=log(log X/log P)≫L containing at least X/((log X)(1+t)²) simple primes. No upper bound on t is imposed. Put

    Y=X^(1/t³),    U=X^(1/log t).

In [Y,U] the prime reciprocal mass is 3 log t−log log t+O(1). The primes receiving fewer than X^(1−2/log t) simple payments in this band have reciprocal mass ≤2 log(1+t)+O(1). Indeed discard their suppliers at cost ≤ X^(1−1/log t), then apply the two-residue upper sieve forbidding −1 at those primes, exactly as in the final band of Cumulative.

Among the remaining primes discard q ≡ 1 modulo 2K and those with K not dividing e_q. Estimate (3) in [Routing](Routing.md#why-most-receiving-bases-require-a-large-power-of-two-in-their-exponent) costs O(L^−0.45 log t)=o(log t) by summing doubling bands. Its local proof requires only the small-supplier condition, which holds since P is the first split prime. The restriction on log log a was needed there for a different sum over all supplier bands. Here log Y=L exp(t)/t³ exceeds L^5 eventually.

The surviving q have reciprocal sum tending to infinity. They have even exponent, so after discarding D=2, they have distinct labels and number ≥Y. Every odd factor of their labels is 1 modulo 2K by the order argument in Routing. There are ≫log Y disjoint paths with these middle primes and with final primes ≥K log Y/10. Indeed there are at most (log Y)/20 such progression primes below the cutoff. If fewer than (log Y)/10 paths are selected in a maximal family, at least Y−3(log Y)/10 middle primes remain. Their labels use at most 0.35 log Y odd primes by the same maximality argument, and so number at most 2^(1+0.35 log Y), a contradiction.

Thus this band supplies ≫log X/t³ disjoint paths, each with middle exponent ≥X^(1−o(1)), without abc. This exceeds K by an unbounded factor since t≫L. The bound on the final prime is smaller than the X^(1−o(1)) bound obtained with abc in Capacity.

## Verification and limits

Run python3 check_pell_supply.py with SymPy for the [finite tests](pell_controls.log) of descent, index factors and synthetic networks. The [test code](check_pell_supply.py) is separate from the formal descent. The analytic sieve and global conclusions are written proofs.

Inequality (2) forces vanishing tail if the path count is o(log T) with fixed Y,R₀. It does not impose that growth condition. The number of disjoint paths might grow quickly, and a limiting product on fixed powers could still reach 2.
