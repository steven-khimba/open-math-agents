# Two generations of cofactor payments when the exponent of 3 is even

Let n be unitary perfect, b=v₃(n) even tending to infinity,
a=v₂(n), A=a log 2, N=b log 3, E=A+N, S=√(N log b), L=log b.
Use natural logs. Write Δ=log n−2E. With B=0.0457809603…
from [ReturnPeriod](ReturnPeriod.md), for every fixed 0≤β<1,

    Δ ≥ β A + (2√(1−β) − (2−β) B − o(1)) S.                    (1)

In particular Δ≥(1.90843…−o(1))S, improving the coefficient
0.72758… in [SelfProfile](SelfProfile.md). At β=1/2 we also get
Δ≥A/2+(1.34554…−o(1))S. The proof does not assume that
residual prime factors have distinct suppliers or that paths
never meet. This is still a sublinear gap when A=O(S).

## Accounting

A violation forces A,Δ=O(S) by (6) of SelfProfile: that estimate
gives (1−β)A≤O(S+√(A+N)), which implies the claim. In this
regime write f_p=v_p(n), Z_p for the part of p^f_p+1 coprime
to 6 and T=Σ_{p>3} log Z_p. From the exact accounting and
critical-scale argument in SelfProfile we have

* T=Δ+o(S). The primes P,B₂ above 3 dividing 3^b+1, 2^a+1,
  respectively, together pay o(S) binary log weight.
* Let Q be the simple q in P with 3|q+1. Write
  q+1=2z_q 3^h with 3∤z_q, so z_q=Z_q since q≡1 mod 4.
  Then Σ_Q h log 3=N+o(N).
* The total height of all primes above 3 outside Q is O(S).
  Indeed each repeated P row costs a positive fraction of its
  height in T outside finitely many pairs by lifting. Simple P
  rows outside Q cost log((p+1)/2). Outside P the height is
  at most T+A+O(1) from the product identity.

Fix J>1, let Q₀ consist of q∈Q with m=2z_q≤b^J, and put

    Z=Σ_Q log z_q,       Ψ=Σ_{Q₀} min(log z_q,L).

We prove

    T ≥ Z+Ψ−o(S),             T−A ≥ Ψ−o(S).                      (2)

## Copies and their costs

Label each prime occurrence in exp(T)=∏_{p>3} Z_p separately.
An occurrence of t has weight log t and successor cost
R_t=(log Z_t)/f_t. Each t has at most f_t labels, exactly f_t
if t is outside P∪B₂. There are none for t in Q, since its only
copy already comes from 3.

For fixed K, on t≤b^K and t outside Q, put x=log t and
l=γL with 0<γ<1/2. Then

    log Z_t ≥ (f_t−1)x + min(x,l) − error_t,                  (3)
    Σ error_t=o(S),

with nonnegative errors. Indeed the full 2,3 part of t^f+1
is at most f times that of t+1 by lifting for odd f and by
congruences for even f. For the primes with the part of t+1
coprime to 6 below b^γ there are O_K(b^γ L²) possibilities
by choosing that part and the two valuations. Allow O_K(L)
loss per such prime. For all other primes use the log of the
coprime part, at least l. The extra log f errors sum to o(S)
by concavity: Σ f=O(S) outside Q and there are O(S/log S)
distinct primes there by the factorial bound.

Take as generation zero all labels from Q₀. For a prime p
receiving n_p such labels, put weight n_p/f_p on every label
from p in generation one, provided f_p≤F, with F fixed.
These two groups are disjoint by source, since n_p=0 on Q.
No label has weight above one. The total weighted successor
cost of the two groups is

    D = Σ_p n_p R_p
         + Σ_{p:f_p≤F} (n_p/f_p) Σ_{t copies in Z_p} R_t.

By (3), R_t≥min(log t,l)−error_t/f_t. In the second term
all t≤2b^(JF), and the combined error is o(S) since no label
is used twice. Thus the inner sum contributes at least
min(log Z_p,l) before errors.

For f=f_p≤F and x=log p set y=(f−1)x+min(x,l). The total
cost per initial copy is at least

    [y+min(y,l)]/f ≥ min(x,2l)

before errors. For x≤l this follows from y=fx. For x>l
the numerator is (f−1)x+2l. The error from replacing log Z_p
by y is at most 2 error_p/f per copy. For f>F the first term
alone gives x−x/F before errors by (3). Since the initial
weight is at most T=O(S), first let F grow and then γ tend
to 1/2. Using Σ min(x_i,2l)≥min(Σx_i,2l) within each z_q,
and min(x,2γL)≥2γ min(x,L), we obtain D≥Ψ−o(S).

To prove the first inequality of (2), D≤T−Z since all labels
receiving successor costs occur at primes outside Q, with
total fractional use at any t at most f_t. For the second,
reserve from each label t outside P∪B₂ exactly its share of
the binary payment of t, divided equally among f_t labels.
This reserves A−o(S) since 3 pays one binary copy. The weight
remaining on every label is at least R_t up to its share of
log(1+t^(−f_t)); the same holds when nothing is reserved.
The errors sum to at most log 2 by unitary perfection. Thus
T−A≥D−o(S), finishing (2).

## Combining the estimates

Take the convex combination T−β A ≥ (1−β)Z+Ψ−o(S).
For each q use u=h log 3/S, v=log(2z_q)/L as in ReturnPeriod.
Put α=1−β, t=2√α/(1+α), and take 0<c<t. For v≥1 the
normalised cost αv+1 is at least 2√α √v≥(1+α)c u.
For v>J choose J>4/α, so even αv alone suffices.
For v<1 the cost is (1+α)v. Replacing log z_q by log(2z_q)
costs O(1) per row, hence o(S) by |P|=o(S).
It follows by (1) of ReturnPeriod and λ=L/S that

    (T−β A)/S ≥ (1+α) λ Σ_Q [c u−(cu−v)₊]−o(1)
              ≥ (1+α)(c−B)−o(1).

Let c tend up to t. This proves (1).

The argument deliberately stops at two groups of labels.
A simple recipient with x>l may have log Z_p close to l,
so iterating the same local estimate does not automatically
give three times l.

[Finite checks](check_return_period.py) exercise digit windows,
fractional copy allocations with cycles and shared destinations,
the local price inequality and the numerical integral. The [log](return_period.log)
also includes exact copy accounting on the five known examples.
These checks do not certify the asymptotic proof.
