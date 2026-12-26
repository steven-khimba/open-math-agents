# Shared suppliers and separate large payments throughout the trees

Use [Trees45](Trees45.md), its parameters and natural logs. The
following refinements hold together under the same assumptions.

1. For a tree vertex q in layer i we may require e_q≥E_i, where
   E_1=X^0.9 and E_{i+1}=Y_i^0.9. In particular e_q≥q^(exp(w)/2).
2. The b children of each branching q have at least Y_i^0.9
   common suppliers p in the same layer as q. Each has e_p≥E_i
   and k_p=k_q, and ord_r(p)=2k_q at every child r. For the
   single-copy type each pays every child exactly once. For the
   multiple type every such p has e_p divisible by the product
   of all b children. One may reserve ⌊Y_i^0.8⌋ such suppliers
   privately per sibling set.
3. At **every** tree vertex q with k=k_q<G, even on the last
   layer, attach additional distinct primes z>q^(1/V^8) of
   order 2k for q, carrying together at least
   (1−3/V) k log q in log weight from q^k+1.
4. For each multiple-type sibling set, and every nonempty
   subset of it with product d, attach further distinct primes
   z>q^(1−1/V) of order 2kd for q. Together at that order
   they carry at least (1−3/V) C log q from q^(kd)+1.

All attachments divide q^e_q+1 and obey the same disjointness
as the original ones. Statement 4 provides 2^b−1 distinct
orders in addition to statement 3. The weights include
multiplicity. We give a paper proof without abc.

## Frequent patterns

Before constructing subtrees in layer i<h, consider the present
primes q there with e_q≥E_i, k_q<G, after the lifted-square
exclusion of Trees45. A pattern specifies k_q, a set of at
most b child primes r in the next layer with ord_r(q)=2k_q,
and a common payment type (single or multiple). Omit every
q realising any such nonempty pattern with fewer than Y_i^0.9
realisations. This costs at most

    2J(b+1) U_{i+1}^b Y_i^0.9 = o(Y_i/G²)

primes since log U_{i+1}=exp(−w)log Y_i. It subsumes the
single-child deletion in Trees45. Every hit has e_r≥E_{i+1}
by the singleton test. Every multiple payment requires r|e_q
by lifting, for all realisations counted. The top-level common
simple suppliers already give e_q≥E_1 at the roots. In their
initial sieve deletion replace M⁴ by E_1 at cost X^0.9 U_1.
The claimed exponent comparison follows from log U_i≤exp(−w)
times the log of the preceding lower endpoint, using X before
layer 1. Private choices can be made at the end since each
layer has only M^(1+o(1)) sibling sets, and even all the tree
vertices and attachments together number ≤M^(1.5+o(1)).
The band of common simple suppliers is above the layers.

## The base order for small k

For q in a band [B,2B) as in Heavy45, restrict to q≡1 mod 2l
for any dyadic l≤G. Write β=V^(−8). For k<G repeat the
small-prime argument there with cutoff (2B)^β and prime-power
threshold √B. The discarded large powers cost O(B^β(√B+1))
integers per k by counting roots. The remaining small odd
prime log weight summed over q and divided by B/(l log B) is

    ≪ β log B + log²(2k).

Here the modulus 2l z^i≤B^0.6 keeps the Brun–Titchmarsh
constant bounded. Losing more than k log B/V therefore costs
O(Vβ+V/log B) in relative proportion after summing all dyadic
k<G. For k=1 discard q with ν₂(q+1) log 2>log B/V by counting
integers, at negligible cost. At k>1 only one copy of two occurs.

Forbid an arbitrary F of size ≤M³ as in Heavy45. In addition
forbid **all** vertices in the already constructed subtrees
of the next layer, including attachments. This adds at most
U_{i+1} M^(0.5+o(1)) vertices, or zero in the last layer.
A hit on this union above (2B)^β costs in total at most

    O((M³+U_{i+1}M^(0.5+o(1))) G (B^(1−β)+1))

integers by counting roots. This is o(B/(G log B V⁴)) since
exp(−w)=o(β) and log M=o(β log B). Thus outside the required
exception attach enough payments to reach statement 3, using
≤2k/β≤2C slots.

## The subset orders

For D=kd as in statement 4 one has Y_{i+1}≤D≤G U_{i+1}^b
and the number of possibilities is also ≤G U_{i+1}^b. The
logarithm of this upper bound is o((log B)/V). In the
[proof for subset orders](Destinations44.md) take A=1,
Z=Y_{i+1}, η=1/V. Each r|d has exactly k possible classes
since q^k=−1 mod r. The loss from smaller orders is o(D log B/V)
by b/Y_{i+1}=o(1/V). The same root count excludes large powers
of small primes at relative cost B^(−1/(2V)+o(1/V)).
For the remaining primes ≤(2B)^(1−η), that proof gives mean
log weight O(V k^j log B/d) for j prime factors of d,
normalised by B/log B. Thus loss above D log B/V summed over
all possible d,k costs

    ≪ Σ_{k<G dyadic} (V²/k) (∏_{r≥Z prime}(1+k/r²)−1)
    ≪ V² J/Z = o(1/(GV⁴)).

The excluded union from the previous section costs
B^(−1+O(1/V)) in relative proportion for hits at these large
primes by counting D roots per modulus per candidate D.
As D>C, at most 2C slots suffice at each of these orders.

## Joint assignment

Construct trees backwards as in Trees45. At each layer assign
the original high-k attachments and the new low-k attachments
there, using the final lower-layer trees. Only low-k assignments
need the additional exclusion of all lower subtrees since a
high-k vertex has no children. A low-k parent first chooses
disjoint child trees as before and then requests its attachments.
Orders at one parent are different across slots for different
subsets and the base order. Within each order use distinct
primes. Add loads only upon full success. The total slots per
tree are ≤(1+b)^(h+1)(1+2C·2^b)=M^(0.5+o(1)), and total direct
load over all layers is O(V C 2^b)=M^(0.5+o(1)). Thus the
saturation threshold M^(−2) still leaves fewer than M³ forbidden
or saturated primes. Failures are covered by the estimates with
the final forbidden set, uniform over the chosen subsets.
The squared-load argument, ancestor collision count and common
supplier selection of Trees45 now apply unchanged.

This controls selected payments at every vertex, but k can be
tiny compared with e_q. The selected payments need not represent
a positive fraction of the full output.
