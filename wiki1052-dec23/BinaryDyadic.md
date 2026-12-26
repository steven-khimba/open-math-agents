# The order obstruction for a single recipient and a parity bound for many

Let n be unitary perfect, a=ν₂(n) and b=2^ν₂(a)≥8. This includes
all sufficiently large powers of two a. Write F=2^a+1, S for its
prime divisors (the seeds), s=|S|, and m for the number of odd
primes in n. At each odd prime write X_p=p^e_p and
X_p+1=2^t_p h_p with h_p odd. Logs are binary.

The results below are unconditional. They impose no bound on
the number of paths, suppliers or prime factors of F.

## A valuation obstruction

For each seed p, suppose h_p=y^f with y>1 odd, f≥1. Then

    y ≡ ±1 mod b·2^ν₂(e_p).                                       (1)

For odd f the stronger congruence y≡1 mod 2b·2^ν₂(e_p) holds.
The assertion also applies to an arbitrary perfect-power
representation of a composite h_p.

Indeed ord_p(2) has 2-part 2b. Thus p≡1 mod 8 and 2 is a
quadratic residue, giving p≡1 mod 4b. In particular t_p=1.
By lifting,

    ν₂(h_p−1) = ν₂(p−1)+ν₂(e_p)−1.

This proves the assertion for odd f. If f is even, use
2y^f≡1 modulo p. The order of y modulo p must have 2-part
2b·2^ν₂(f). Consequently

    ν₂(y²−1) = ν₂(h_p−1)−ν₂(f)+1 ≥ log b+1+ν₂(e_p).

One of y±1 has valuation one, proving (1).

In particular a seed with only one odd recipient q must pay
q≥b−1. If q≡−1 modulo b, its payment has even valuation.
For dyadic a, the lower bound is a−1 even when q receives a
partial payment with arbitrarily high multiplicity.

Since F≡2 modulo 3, at least one seed p≡2 modulo 3 occurs to odd
valuation in F. **Every such seed** either receives an odd number
of extra copies from odd rows or has odd full exponent. In the
latter case 3 divides h_p, which by (1) cannot be a power of 3.
It is therefore a head paying at least two distinct odd primes.
In particular if no seed is shared, there is necessarily such a
branching seed. This strengthens the basic alternative of
[OrderPreservingLifts](OrderPreservingLifts.md) for large b.

## A parity test for the full size contribution

For any subset U of seeds put D=∏_{p in U} h_p. Let J consist of
the nonseed odd primes q with t_q≤2 and ν_q(D)=e_q. Let R
consist of the nonseed odd primes q with t_q≥3 and ν_q(D)=e_q.
Then

    log n ≥ 3a − s + log D − 2|J| − Σ_{q in R} t_q − 2.            (2)

The coefficient 2 on J can be replaced individually by t_q.
In particular R is empty if the product D has even valuation at
every q≡7 modulo 8, since t_q≥3 requires both that residue and
an odd e_q. The test is on the **combined** product, so odd
payments to one prime from different seeds can cancel in pairs.

To prove (2), put V=∏_{S} X_p/F and H=∏_{q outside S, q odd} h_q.
The [exact size identity](ScaleDensity.md#exact-size-identity-and-a-growth-alternative)
gives n/8^a>VH/2^s. All copies in D on seed bases divide V by
the odd valuation balance. For a nonseed q with d=ν_q(D)>0
we have d≤e_q. With equality h_q≥q^d/2^t_q. Otherwise

    h_q ≥ q^d q/2^t_q ≥ q^d q/(q+1).

There is no loss unless q+1 is itself a power of two. In those
exceptional cases the total log loss is less than two since
the factors q/(q+1) are distinct 1−2^(−j) for j≥2 and their
product is at least 1−Σ_{j≥2}2^(−j)=1/2. This proves (2).

Now let U consist of the seeds whose h_p has **squarefree part**
equal to 1 or a prime, meaning h_p is a square or a prime times
a square. This includes every single-recipient seed. Since
h_p≡1 mod 2b, an odd-multiplicity prime occurring alone in
the squarefree part is 1 modulo 8. Therefore R is empty and

    log n ≥ 3a + Σ_{p in U} log X_p − s − |U| − 2|J| − 2.          (3)

If U consists only of single-recipient seeds, the 2|J| term
can be replaced by |U|. Indeed for any q in J either q≡1
modulo b or every payment from U to q is even by (1). In the
second case e_q is even. Either way t_q=1. This gives the following consequences.

* If all seed outputs have one odd recipient, then
  log n≥4a−3s−2, hence log n≥4a−O(a/log a).
* If all seed outputs are squares or primes times squares,
  then log n≥4a−O(a/log a) as well. If log n<4a then
  m=O(a/log a) by the product of the first m integers.
* If log n=3a+o(a), then all but o(a) bits of F, counting
  multiplicities, must be sent to seeds whose odd output
  has **at least two distinct odd-multiplicity prime divisors**.
  Indeed (3) bounds the total full-power log height of the
  excluded seeds by o(a).

Here s=O(a/log a) follows from the same factorial bound applied
to F. Only the single-recipient size estimate has an error
depending on s alone. The broader parity test supplements the
[internal payment estimate](InternalPayments.md) by counting
even payments to high-cost primes too.

## A packing refinement

For the squarefree-part choice of U put
L=max(0,log(m²/(a+1))) and B=L+log(1+L). Then

    log n ≥ 3a + Σ_{p in U} log X_p + (m−|U|) B − O(m).            (4)

Assign each odd nonseed prime q to one supplier. If t_q≥3,
choose a supplier outside U, possible since e_q is odd and all
payments from U to it are even. Apply the one-factor-per-row
accounting of [GeneralPayment](GeneralPayment.md). On U the
assigned discounts cost at most two bits per assigned target.
Every other row with an assignment retains at least the log
of (q+1)/2^t_q from any one assigned q. An unassigned row r
retains log h_r≥log((r+1)/2^t_r). Thus no prime is counted
more than twice in the packing estimate (3) there. Summing
proves (4). In particular all these bounds allow shared seed
primes and repeated powers on the same footing.

Combining the two ranges m≤2s and m>2s, (4) has the uniform
corollary

    log n ≥ 3a + Σ_{p in U} log X_p − O(s+√a).

Indeed when m>2s the packing term absorbs the O(m) loss once
m/√a exceeds a sufficiently large absolute constant.

## A rank obstruction and private recipients

There is a simultaneous form. Make a matrix over the two-element
field. Its rows are seeds. The columns are primes q with t_q≥3
whose odd suppliers are all seeds. The entry at (p,q) is
ν_q(h_p) modulo two. Call a row dependent if it is in the span
of all the other rows, and include zero rows. Write D₀ for this
set of rows.

    log n ≥ 3a + (1/2) Σ_{p in D₀} log X_p − O(s+√a).              (5)

Indeed every row subset summing to zero permits the assignment
in (4). A target with a nonseed supplier can be assigned there.
A column in the matrix has odd total, so a subset summing to zero
cannot contain all its suppliers. Average the corollary of (4)
over the kernel of the transpose. A coordinate occurs in some
kernel vector exactly for a dependent row, and then occurs in
exactly half of all vectors by translation.

A direct size estimate gives another restriction. Let U₀ consist of seeds that supply **no** q with
e_q=1 and t_q≥3. In (2) applied to U₀, each q in R has e_q≥3,
so Σ_R t_q≤(log D)/3+|R| by t_q≤log(q+1). Therefore

    log n ≥ 3a + (2/3) Σ_{p in U₀} log X_p − O(m).

Consequently at log n=3a+o(a) one may discard o(a) bits of F and
require simultaneously that every remaining seed has a simple
recipient q≡7 modulo 8, has at least one other odd-multiplicity
recipient, and is outside the span of all other rows in the
matrix. The simple recipient itself certifies this last property.
The rank estimate also works after dropping any column that has
a supplier outside the selected seed universe, with the rows
restricted to that universe in (5).
