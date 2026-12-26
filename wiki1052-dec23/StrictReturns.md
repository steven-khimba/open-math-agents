# A strict bound for simultaneous returns at all exponents

Let p be an odd prime with p^e exactly dividing a unitary perfect
number. From p^e follow odd powers X on other bases that are supplied
in full by their parent (X divides the parent's successor). Stop before
re-entering p. At any nonempty selection of distinct sites v on these
paths choose 1 ≤ h_v ≤ ν_p(X_v+1). Put

    j = Σ h_v,     b = e−j,     t = min h_v.

Then **t < b** except for the two possible paths
3² → 5 → 3 and 7² → 25 → 13 → 7, each with b=t=1.
This includes branching, nested sites and partial payments.
The exceptions describe local divisibility only.

In particular, at every exponent e≥3 at least two copies of p
must come from outside its own whole-power descendants. For each
threshold t≥1 the total returned at sites paying at least t copies
is at most e−t−1 whenever that set is nonempty, subject to the same
exceptions. Ordering m payments by increasing size and applying the
bound to each suffix gives

    e−1 ≤ 2^m (b−1).

Indeed the successive deficits start at b and end at e, and each
increases by at most its current value minus one. This is a discrete
strengthening at small deficits. [ReturnDensity](ReturnDensity.md)
gives better asymptotics in its setting.

## Proof

Retain the selected sites and all their ancestors below p^e.
They form a forest since full supply is unique and the odd powers
strictly decrease. At unselected sites put h_v=0. Write

    p^e+1 = R ∏ X_root,     X_v+1 = a_v p^h_v ∏ X_child.

All multipliers including R are positive even integers. Cancellation
gives

    K = R ∏ a_v = p^b (1+p^(−e)) ∏ (1+1/X_v).

The abundance factor is strictly between 1 and 2 since the binary
row is omitted. Hence b≥1. Suppose t≥b and put P=p^b. Then P<K<2P.

Replace each selected X_v by Y_v=−1 and at unselected vertices
recursively use Y_v=a_v ∏ Y_child−1. These odd nonzero integers
agree with X_v modulo P. Thus T=R ∏ Y_root is even and congruent
to 1 modulo P, so |T|≥P−1.

Let A_v be the product of multipliers a over the entire subtree at v.
Then |Y_v|+1≤A_v. At a selected vertex this is 2≤A_v. Else use

    |Y_v|+1 ≤ a_v ∏ |Y_child|+2 ≤ a_v ∏ (|Y_child|+1).

If any selected vertex has A_v≥4, the stronger bound |Y_v|+1≤A_v/2
holds there and propagates up through unselected parents. A selected
ancestor itself has A≥4. Hence |T|<K/2≤P−1, impossible. Every selected
site is therefore a leaf with a_v=2, and every leaf is selected.
Their values 2p^h−1 force distinct h since the bases are distinct.

## The excess is exactly one

Assign each vertex to any leaf below it. At distance k above a leaf
with exponent h its value is at least 1+2^k(2p^h−2). Each leaf has
at most one ancestor at each distance. Using natural logarithms,

    log(K/P) < p^(−e) + Σ_{h≥b} 1/(p^h−1)
             ≤ 1/(pP) + 1/((P−1)(1−1/p)).

For P≥5 this gives P log(K/P)<1/3+15/8=53/24, whereas
P log(1+3/P)≥6P/(2P+3)≥30/13 by log(1+x)≥2x/(2+x).
Thus K<P+3. For P=3 this follows already from K<2P.
Parity forces K=P+1.

Now K−2≤|T|≤K−R, using ∏ |Y_root|≤(∏ A_root)−1.
Equality forces R=2 and a single root, since two or more positive
factors give ∏ (|Y|+1)−∏ |Y|>1. Equality throughout the subtree
inequality forces every internal vertex to have one child and a_v=2.
With s vertices the chain gives

    P+1 = 2^(s+1),     p^e+1 = 2(1+2^s(p^j−1)).

Consequently p^j=P. Also b=1 since even b gives p^b+1≡2 modulo 8
and odd b>1 gives an odd factor (p^b+1)/(p+1)>1. Hence e=2.
The [quadratic path classification](LowPowerReturns.md) gives the
two stated exceptions.

[Independent check](check_strict_returns.py) factors successors for
all odd primes p≤100 and 2≤e≤12. It allows repeated bases and ignores
abundance, so overcounts potential whole-power returns. The
[output](strict_returns.log) is a finite check only.

## A global bound after cutting cycles

Contract each unsplit odd row into the group of its nearest upstream
split prime or 2. Such a source exists by strict descent in the forward
direction. Remove self-returns. At each split p let I_p=p^b be its
remaining input, O_p the product of its payments to other split primes,
k_p the binary valuation paid by its group, and A_p its group's
abundance. Cancellation gives

    2^k_p O_p = I_p A_p,      k_p≥1,      1<A_p<2.

In particular O_p<I_p. Let D be the product sent from the binary
group to split primes, and F the product on any set of directed edges
whose removal leaves the odd split graph acyclic. Use 1 for an empty
product. For any topological ordering p_1,…,p_s of the remaining graph,

    2^(i−1) I_(p_i) < 2 D F,      I_(p_i) ≤ D F,
    Σ I_p < 4 D F.

For s>0 the sum bound follows by geometric summation (and is trivial
for s=0). To see the pointwise bounds, start with all binary-group
payments and cut payments available at their targets. At step i all
inputs to p_i are available. Consume them and append only its uncut
odd outputs. The product available starts at DF and decreases by a
factor at most A_(p_i)/2 at each step, in the sense that the new
product is at most that fraction of the old one. The product of all
processed abundances is less than two because the groups are disjoint
and omit the binary row.

Consequently, writing w_p=p² except w_3=3 and w_7=7, and sorting
these weights in decreasing order w_(1),…,w_(s), one has

    D F > max_i 2^(i−2) w_(i)       (s>0).

Indeed at least one of the i heaviest vertices occurs at position i
or later, and I_p≥w_p by the theorem. Thus if r split primes exceed
a threshold L≥7 then DF>2^(r−2)L² for r≥1. In an acyclic graph this
directly bounds r in terms of binary-group supply. In general it is a
lower bound on the payments needed to break all cycles. It leaves
large mutual payments possible and does not establish finiteness.


## The two exceptional blocks are sinks

If a split p has b=1 after all its whole-power returns are counted,
the classification above leaves only 9 → 5 → 3 or 49 → 25 → 13 → 7.
All odd outputs are internal, as is seen by adding one to each full
power. Their abundances are 4/3 and 8/7 respectively. They cannot
coexist since they require different full powers of 5. Thus at most
one split prime has b=1 and **every vertex on a nontrivial cycle of
the contracted odd graph has input at least p²**.
