# A multiplicative gain for returns at an individual exponent

All logs are binary. Put N=e log p for a full prime power p^e in
a unitary perfect number. Write e=bu with b a power of two and u odd.
For 0<r<1 and t>0 put

    G(r,t;u) = Σ_{d|u} (φ(d)/d)^t (d/u)^r
             = ∏_{q^f ‖ u} [q^(−fr)+(1−1/q)^t Σ_{j=0}^{f−1} q^(−jr)].

Use the forest of [TwoReturns](TwoReturns.md). At p select distinct
odd first recipients and disjoint trees through odd primes other than
p. An edge to q carries the full q-part of the parent's successor.
In each tree keep payments back to p at up to k vertices and trim
to their paths. At p=2 take the full binary payment at each mark.
Write j for the total number of copies kept, I for the product over
trimmed vertices of their full powers divided by their incoming
payments, and

    B = (e + 1_{p=2} − j) log p + 2 log I.

Thus for p=2 this is exactly F+2J in [ForkRigidity](ForkRigidity.md).
Empty branches and omitted first edges are allowed.

**Pointwise bounds.** For sufficiently large N, uniformly in p,

* With one mark per branch,

      B ≫ √(N log log N) G(1/2,1;u).                               (1)

* With up to two marks per branch, comparable or incomparable,

      B ≫ N^(1/3) G(1/3,1;u).                                     (2)

* For any fixed k≥1 and odd p, or at 2 if the first recipient
  in each tree is unmarked,

      B ≫_k N^(1/(k+1)) G(1/(k+1),1;u).                          (3)

* For immediate returns alone at odd p, allowing extra inputs,

      B ≫ √(N log N) G(1/2,1/2;u).                               (4)

There is also a result independent of unitary perfection. For every
odd prime p and e≥1 with N large, the log of the p-free part of
σ*(p^e+1) satisfies the same lower bound as (4).

No averaging, Artin theorem or abc input is used. At squarefree u
the factor in (2) is ∏(1+q^(−1/3)−1/q). It grows without bound
along products of the first m odd primes by divergence of the sum
of reciprocal primes. For a prime u it tends to one and for u=1
it equals one. These are multipliers in lower bounds, not estimates
for the ratio of actual costs. They leave the unrestricted problem open.

## Separating the first payments

Set Z=bd log p, η=φ(d)/d for d|u. For every odd q dividing p^e+1,
let 2bd be the order of p modulo q. This indexing follows because
the order divides 2e but not e. Work with the shortened payment

    X=q^ν_q(p^(bd)+1),     X | p^(bd)+1,     X≡1 mod 2bd.

The actual first payment is X q^ν_q(u/d) by lifting. The product
of all removed factors divides u since the bases are distinct.
Move each removed factor into the extra input at the root of its
selected tree. This preserves its full power and all its descendants.

Include the binary part of p^e+1 in group 1 when p is odd.
Let L_d denote the sum of logs of all shortened payments in group
d, including that binary part. Then

    L_d ≥ η Z − 2 − log u.                                        (5)

Indeed the product is Φ_(2d)(p^b) divided by the copies removed
from that cyclotomic factor. By Möbius inversion of the lifting
formula a base of index i contributes one extra copy at each
d=i q^h|u with h≥1. All such copies together multiply to a
divisor of u. The log of the cyclotomic factor differs from ηZ
by less than 2 since Σ_{j≥1} log(1+2^(−j))≤1/ln 2.
This is the [ReturnLayers](ReturnLayers.md) correction with
lifted copies put aside instead of moved back into the first edge.

For each trimmed tree let W multiply its extra inputs after
shortening, V multiply the remaining outputs after division by
child edges and kept powers of p, and D=log(WV). Let U_d be
the log of the unselected shortened first payments in the group,
including any binary part. Define C_d=U_d+Σ D there. Cancelling
edges and using total abundance at most 2 gives

    Σ C_d ≤ B + log u + 2.                                        (6)

Indeed before shortening, the product of all remaining outputs
times unused first payments is (p^e+1) I p^(−j) times the product
of 1+1/Q at selected full powers Q. Shortening adds at most log u
to the cost and only decreases the unused payments.

It suffices to work on groups Z≥√N. They account for a 1−o(1)
fraction of each G above for fixed r,t, since the discarded terms
total at most τ(u) N^(−r/2)=o(1) and G≥1 for the stated parameters.
Here τ(u)=u^o(1) follows by bounding each f+1 by q^(εf) outside
finitely many primes, with a constant on the remaining ones.
Uniformly η ≫ 1/√log(2N), since the i-th odd prime is at least
2i+1 and ∏_{i≤m}(1+1/(2i)) ≪ √(1+m). Thus (5) gives
L_d≥(1−o(1))ηZ.

## The local charge for k marks

Write T for the kept weight on a tree. The local polynomial
estimate (2) of TwoReturns applies with exponent bd in place of
e since X divides p^(bd)+1. Its other inputs, the vertex equations
and the abundance bound, are unchanged. Each unmarked vertex
costs at least one bit of D, and every vertex does at odd p.
If D>0 then D≥1 and the local complexity is ≤(k+3)D, so

    log X ≤ T+D ≪_k Z^(k/(k+1)) D.

Zero cost is impossible at odd p or with the first recipient
unmarked. For p=2 and k≤2 the only zero-cost possibilities are
X=3 and X=2^t(2^s−1)−1 with t≤2 and distinct prime indices s.
The proof in [TwoReturns](TwoReturns.md#applying-the-estimate-at-2)
applies with bd in place of a and gives s≪√Z. Thus they account
for O(Z/log Z)=o(ηZ) bits in this group by the elementary prime
counting bound. Adding U_d gives C_d ≫_k η Z^(1/(k+1)).
Summing and absorbing log u+2 proves (2) and (3).

## One path per first edge

Use the compression of [PathSpacing](PathSpacing.md) with
WX=V p^h−E, 1≤E≤2VW, T=h log p and v=log(4VW)=2+D.
The only zero-cost case is X=3 at 2 and can be dropped.
Declare a path exceptional if T>Rv with R=100√(Z/log log Z).
The collision proved there, equally valid in binary logs, gives

    T²≤14 Z v,     T<14Z/R,     v<14Z/R².

If any exception occurs then log p≤T forces bd≥Z^(1/3)
eventually. The shortened inputs give X≡1 modulo bd without any
excluded bases. For two exceptions with h₁≥h₂ write S=E+W.
Then V₁ S₂ p^(h₁−h₂)≡V₂ S₁ modulo bd. Unless the two integers
are equal their logs force T₁−T₂≥(log Z)/4 eventually.
The equality classes are values of V p^h/S. Each triple (V,S,W)
in one class determines X and thus occurs at most once.
The multiplicity is ≤2^(42Z/R²)=(log Z)^0.0042. Therefore
the sum of exceptional T is

    ≪ (log Z)^0.0042 (Z/R) (1+Z/(R log Z)) = o(ηZ).

Every path satisfies log X≤T+D. Nonexceptional T≤3RD, so
C_d ≫ η√(Z log log Z). Summation gives (1).

## Direct returns and the second unitary sum

For odd p only, let Q be the actual full power at an odd recipient,
X the shortened input. Set Q+1=V p^h with p∤V, W=Q/X,
D=log(WV)≥1, T=h log p. One can retain every copy on each
chosen direct return, since this only decreases B. Set

    R=1000√(Z/(η log Z)).

On T>RD the same collision gives T≤42Z/R and D≤42Z/R².
Thus bd≥Z^(1/3) if any exception exists. Here W is itself a
power of the recipient base, so Q≡1 modulo bd. The congruence
V p^h≡2 modulo bd implies p∤bd for any exception, since p is odd.
For two exceptions V₁p^(h₁−h₂)≡V₂ modulo bd when h₁≥h₂.
Equality would force Q₁=Q₂. Hence again T is spaced by
at least (log Z)/4. There is no multiplicity factor, giving

    Σ_exceptional T ≤ (42Z/R)(1+168Z/(R log Z)).

The last expression is <ηZ/4 for all sufficiently large Z. Thus C_d ≫ ηZ/R ≫ √(η Z log Z).
This proves (4).

For σ*(p^e+1) take Q to be the original first payment itself
before shortening. Its abundance factor is at most 2 individually,
which is all the single-path collision needs. Include the recipients
with h=0, for which log Q≤log V. The sum of log W is at most
log u. The unused binary payment 2^f contributes at least
f−log 3 to the log of the p-free part of 2^f+1, as in
[SelfSpacing](SelfSpacing.md). Therefore the same group bounds
apply with total cost at most the desired log plus log u+log 3.

[Lean](DivisorReturns.lean) checks local identities and a charge
inequality ([axioms](DivisorReturns.log)). [Integer controls](check_divisor_returns.py)
test shortening, the cyclotomic products and the multiplicative
factors ([counts](divisor_returns.log)). The analytic estimates
are written proofs.
