# A sum of cubes removes abc for restricted high exponents

Write a=v₂(n), A=max log₂ X_i over the odd full powers, h_i=(log₂ X_i)/A and E for [weighted supplier entropy](Entropy.md). Fix 0<ε<1/2 and an integer M. Suppose

* at h_i≥1/2−ε every exponent is ≤M,
* in this range no exponent is a power of two ≥8,
* at h_i≥1−ε no exponent is a multiple of 9.

Then there are δ>0 and K depending at most on ε,M such that A≥Ka implies E≥(2+δ)A. In particular this holds **unconditionally on abc** if all exponents above the first threshold are at most seven. No constraint is imposed on the other exponents. The unrestricted [entropy gap](EntropyGap.md) uses rational abc. The present argument gives no bound on a.

## An interior payment is necessary

Assume a sequence with A/a tending to infinity and E/A tending to 2. Use **only section 1** of EntropyGap for the normalised cut limits and entropy consequences. We freely pass to subsequences. Call an edge interior when its limiting source height s and limiting recipient height r satisfy 1/2<s<r≤1 and its weight tends to s.

There must be an interior edge along some subsequence. Indeed, if no subsequence had one, sections 3–5 of EntropyGap would give a contradiction. They use section 2 only through the absence of these edges. Equivalently, at a good cut in (1/2,1) each substantial payment would be at most half the peak in the limit. A crossing with both endpoints tending to the cut itself is impossible here since the target has bounded exponent, the payment is partial and the source height tends to the payment weight. The top receiver and return path argument then applies without change.

## Classifying the split before an interior payment

Trace whole parents from the source of an interior payment backwards as in the first two paragraphs of section 2 of EntropyGap. Good cuts just above s have input tending to 1. Adding a whole chain supplied from above such a cut would leave at most 1−s+o(1) entering a set of minimum height at least s−o(1), impossible. Thus we reach a row p^e of limiting height s with at least two suppliers. The original source and this row are joined by whole payments. Consequently

    p^e + R = L q^k,     1≤R<L,    log₂ L=o(A),

where q^k is the original payment. Also **p^e+1 itself** has a prime power divisor of log size (s+o(1))A. Use the first whole child, or q^k if the chain is empty.

Pass to fixed e≤M. If an odd prime d divides e, put u=p^(e/d) and factor

    p^e+1 = (u+1)(u^(d−1)−u^(d−2)+...−u+1).

The gcd of the factors divides d by evaluation at −1. A prime power in the product therefore divides one factor times d. Neither factor can carry log weight s in the limit since both have positive limiting weights. So e is a power of two. It cannot equal two since its two incoming copies would each have weight s/2, with source heights tending to s/2 by the entropy consequences. They would together exceed the limiting input 1/2 at a good cut between s/2 and 1/2. Hence e=4.

At this split every input is upward in the limit and comes from a height equal to its limiting weight. At least one weight must be ≥1/2 by the same cut argument. The only possible division is three copies and one, with 3s/4≥1/2. If 3s/4>1/2 the three-copy edge is itself interior. Repeating leaves exactly

    s=2/3 or 8/9,

since each backwards step multiplies s by 3/4 and the first value ≤1/2 must equal 1/2.

Choose the largest possible s among all interior edges on subsequences of the sequence under consideration. Its target must tend to height 1. Otherwise take good cuts t,u with s<t<r<u<1. The input at t loses at least s passing to u, and both inputs tend to 1. Thus at least s−o(1) crosses u from sources in [t,u). There are boundedly many such edges since each payment into height ≥u weighs at least u/M. A positive limiting edge has limiting source strictly below its target, by the bounded exponent and partial payment, so this gives a larger interior source. Contradiction.

Write f for the fixed exponent of this target q. Thus k/f=s. The case 8/9 requires 9 dividing f, excluded by hypothesis. We are left with s=2/3, and write Z=q^(f/3). The relations now include

    X_q=Z³,     p⁴+R=L Z²,     1≤R<L,     log₂ L=o(A).

## Where the three copies of p come from

The two payments into p⁴ have limiting weights 1/2 and 1/6. Let v be the supplier of p³. All other payments into q than the selected Z² total 1/3 and each is upward in the limit with source height at most 1/3. Hence these payments and the 1/6 payment into p exhaust every good cut just below 1/2. In (1/2,2/3) these same payments together with the half payment exhaust the cut, and in (2/3,1) the inputs to q exhaust it.

Consequently any other row of limiting height ≥1/2 has a single supplier eventually. Otherwise pass to a split subsequence. Its exponent is bounded, so its inputs have positive limiting weights after extraction and come from strictly lower limiting heights. One could choose a good cut just below its height, above the source of one of these inputs, contradicting exhaustion. This also applies when the limiting height equals 1/2, 2/3 or 1.

Trace whole parents from v. Heights strictly increase backwards. No row on this trace can have a split other than p or q for sufficiently large examples, by the preceding subsequence argument, and no whole payment of this size can come from 2. It cannot reach p before q. The chain from p to the supplier of Z² already uses all but o(1) of each member's outgoing weight. A path from p to v would have to diverge, costing at least 1/2−o(1) more at the divergence, including the case of paying back to p from a chain vertex. Thus the trace reaches q.

## The integer contradiction

Let y be the first whole child on the path from q to v. Composing its equations down to the payment p³ gives

    y+D=B p³,    1≤D<B,    y divides Z³+1.

The final obstruction is exact, with no error estimates. In fact it holds for any integers p,Z≥3, 0<R<L and 0<D<B satisfying these paths with y a prime power. From L(Z²−1)<p⁴ follows Z≤p². Also y≥2p³−1>3(Z+1). The factors of Z³+1=(Z+1)(Z²−Z+1) have gcd dividing 3. Thus y must divide the second factor. Write

    Z²−Z+1=J y.

Since p³−1>2Z we have y>2ZB, so 2JB<Z by multiplying by J. In particular JD≤Z−2. Eliminate Z² and y to get

    p³(p−LJB) = LZ−L−R−LJD.

The right side is at least L−R>0, forcing L≤LJB<p. But it is also below LZ<p³. This contradicts divisibility.

## An exact exclusion for other exponents

Independently of entropy, consider two paths of whole payments before their last edges. Suppose the first goes from p^e to a payment Z² into Z³, and the second from Z³ to a payment p^h into p^e. Here Z is an odd prime power and p≥3 an odd prime. Both paths have at least one edge. The equations above still hold with p⁴ replaced by p^e and p³ by p^h, because each step has multiplier at least two. Such a pair of paths is impossible for e≥4 and h≥3e/4.

Indeed Z≤p^(e/2), so p^h≥p Z, using h−e/2≥1. Thus y≥2p^h−1>3(Z+1) and p^h−1>2Z. As above 2JB<Z and

    p^h(p^(e−h)−LJB)=LZ−L−R−LJD>0.

Now LZ<p^(e−h+e/2)≤p^h, again impossible. This is a local exclusion even if other rows have unbounded exponents.

[Lean](CubeGap.lean) checks the cube factorisation and proves the full integer contradiction for e=4,h=3 given J and the three equations, with [axiom output](CubeGap.log). The prime power selection, generalisation and limiting argument are written proofs. [Exact controls](check_cube.py) exercise the local arithmetic. They do not sample additional unitary perfect numbers.
