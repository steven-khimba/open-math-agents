# The two-prime obstruction for six paths

**Computer-assisted research claim.** In any infinite sequence of distinct
unitary perfect numbers with at most six [canonical paths](FourPureGap.md),
eventually there are six paths and

    a = ν₂(n) = 2^j,       F = 2^a+1 = z^v p^g

for distinct primes z,p. Both primes tend to infinity. Multiplicity is
allowed. This is a necessary condition. It gives no construction and
does not settle finiteness. It uses no Vojta hypothesis.

## Proof and remaining equations

Work on extracted subsequences, fixing bounded data and making every
other size tend to infinity. Any infinite set of exceptions would
admit the same extraction. [FivePureFiniteness](FivePureFiniteness.md)
and [SixMoving](SixMoving.md) give six paths, five heads below 2^52
and one growing head Y. [MovingIndex](MovingIndex.md) reduces a to
a power of two or twice an odd integer. [SixShared](SixShared.md)
and [SixDyadic](SixDyadic.md) eliminate the latter alternative.
[SixPeriodic](SixPeriodic.md) reduces the two or three distinct
prime divisors in the first alternative to exactly two.

By MovingIndex the top over Y is Z=z^v. For some 1≤t≤12,

    C=(Y+1)/2,       Z=1+2^t(C−1),       C=p^h D,      p∤D.

The full power on the other binary path is p^e, where p≡2 modulo 3,
g,h are positive odd integers and e=g+h is a power of two. Both
primes are 1 modulo 4a by the Fermat divisor congruence (the order
of 2 is 2a, so the primes are 1 modulo 8, making 2 a square).
Thus D≡1 modulo 4a/gcd(4a,2^t), and D≡2 modulo 3 since C≡1 modulo 3.
In particular D grows at least linearly in a. Substitution gives

    2^t p^e D = 2^a+1+(2^t−1)p^g,
    p^e / 2^a = (1+o(1))/(2^t D) = O(1/a).

The relative error tends to zero because p^g/F=1/Z. In particular
the shared full power loses at least log₂ a−O(1) bits against 2^a.

## The two remaining cases

At least two bounded tops receive payments from the five small heads.
At least one growing top receives no binary payment. There are two
binary recipients, so only the following cases remain.

* **Two growing tops without binary payment.** Both bounded tops
  receive small-head payments. If N is the part of D on bounded
  tops, and A is the product of small-head payments to the two
  growing tops X₁,X₂ without binary payment, then X₁X₂=AD/N.
  Thus X₁X₂ tends to A/N in the 2-adic sense. The individual
  factors need not have rational limits. This is the obstruction
  to applying the periodic argument separately.
* **One growing top without binary payment.** There are three
  bounded tops. One of them is a full power q^f paid solely by C,
  and necessarily

      q > 6.7·10^15,      2^(q−1) ≡ 1 modulo q^(f+1).

  Indeed the single growing top has limit A/N with A fixed as in
  [SixPeriodic](SixPeriodic.md). Its proof only needs the primes
  of N to lie within the [Dorais–Klyve search](https://www.dorais.org/papers/2011-a-wieferich-prime-search-up-to-6-7-times-10-15.html)
  to obtain a contradiction. So N has a prime above that range.
  The two tops paid by small heads have bases below 2^52. Hence
  q is the largest prime of N and its entire exponent f occurs
  there. For d=ord_N(2), equation (1) of SixPeriodic gives
  ν_q(2^d−1)>f. With w=ν_q(2^(q−1)−1), the left side equals
  w+max(0,f−w) because no larger prime occurs. Thus w>f.

The second case requires a base-2 Wieferich prime beyond the cited
search. No upper bound on this fixed prime uniform across all
possible extracted families has been established here.

## Evidence and scope

The local replays include [4,166,077 prefixes](moving_free.log),
[recipient sets](moving_sets.log), [index residues](moving_index.log),
[the signed branch](six_shared.log) and [1,536 periodic cases](six_periodic.log).
The published Wieferich search was used as reported. These notes
have not undergone independent proof review or formal verification.
