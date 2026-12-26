# A second compulsory run for Erdős 1052

Write a=v₂(n)=km, m odd and k a power of two. In the linear
estimate of [ClosedChains](ClosedChains.md) and the marked-index
estimate of [BinaryProfiles](BinaryProfiles.md), we can replace the
hypothesis 2^23 ∤ a by **2^9494 ∤ a**. In particular, if T=τ(m)
and B counts the distinct indices of marked primes in BinaryProfiles,
then under this weaker hypothesis

    T−B ≪ 1+ω(m).

This is a computer-assisted bound on the number of unmarked indices.
It supplies no upper bound for B or a.

## Local argument

Use the hypotheses and notation of [LongStem](LongStem.md), with
b=k and 4|k. Discard also forests containing a chosen prime divisor
of 2^ℓ−1 for each odd prime ℓ<58,379 (choose one per ℓ). This costs
at most 58,379 more forests by disjointness. No factorisation of
these numbers is required.

The first run lasts through 12,600,000 and V(12,600,000)|g,
where V(l) is the lcm of p−1 for primes p≤l with 2 primitive.
Suppose its first gap K satisfies K≤g−60,000.
The same first-gap calculation and 18-place test apply since
10·2^(K+18−g)<1/3. In particular K is odd. There is a leaf at
j=K or K+2 with j≡1 mod 1260 followed by a run of length h≥8
including the leaf. When j=K+2 there is also a path A at K,K+1.
Call the run beginning at j path B. Put G=g+j−1 and R=j+h.

**The original path cannot return through K+58,370.**
Its first return would have odd cost t≥3 with t≤58,371.
Every odd prime ℓ dividing t divides g by the
[finite check](restart.log). Hence its last row 1+2^(K−1)(2^g−1)
is 1 modulo 2^ℓ−1. The returning row is therefore divisible by
2^ℓ−1, contrary to our additional exclusion.

Suppose h<58,350. Exactly one term occurs at each scale through
R−1, since any duplicate there would give α≥1. At scales R+e for
0≤e≤18 the original path is still absent. The following list
overcounts all remaining possibilities modulo primes p with 2^G=1.

* B last had residue 1 at R−1. It skips R.
* If present, A last had value 2^(g+K+1)−3=2^G−3 at K+1.
  Its first return has odd cost h+1+e, giving residue
  −2^(h+2+e)−1 for e≡h mod 2.
* Any new leaf starts at e≡h mod 2 with residue 2^(h+1+e)−1.
  Its index G+h+1+e is prime, so h+1+e is coprime to every
  divisor of G.

After a start or return, every further odd step t sends y to
2^t y−1. Reject 0 and −1 modulo the test primes as in LongStem.

## Finite verification

Run `python3 check_long_stem.py` and `python3 check_restart.py`.
The [second enumeration](check_restart.py) uses the same units
as LongStem with target 2^19 after removing the prefix. It counts
both A and B even when absent from the window. Each such path or
processed leaf contributes at most one unit beyond the window.
The original path can also add at most one. Unseen leaf starts
beyond the window add at most 4/3 units and the normalisation
error is less than 1/3. Thus the integer deficit after subtracting
the counted paths' allowances is at most two. At intermediate
steps the code additionally allows the geometric bound for all
unprocessed starts as in LongStem.

First use 1260|G. Only h≡0,430,1150,1258 mod 1260 survive.
Thus h≥430. Whenever h≥l, the consecutive rows
1+2^i(2^G−1), 1≤i≤l, force V(l)|G by the primitive root argument
of LongStem. For l=430,1258,5000 successively use all primes
p<5000 satisfying 2^V(l)=1 modulo p and the leaf coprimality test
with V(l). This rules out the surviving h below 1258, 5000 and
58,350 respectively. The [log](restart.log) records the counts.
These are Python checks and written deductions, without Lean verification.

Consequently V(58,350) divides both G and g, so divides j−1>0.
It exceeds 2^9494+2. Hence K≥j−2>2^9494.

## Application

For 2^23≤k≤2^9493, we have 3|g by V(12,600,000)|g, so g≥3k.
If K≤2k−1 then K≤g−60,000 and the previous conclusion is impossible.
Thus the first run reaches 2k−1. Its row there is divisible by
2^k+1, forbidden by the [first-index argument](ClosedChains.md#an-obstruction-from-the-first-binary-factor).
Smaller k were already covered. The only extra loss in the global
count is an absolute constant for the discarded forests. The same
replacement applies to consequences using this bound in [LayerPayments](LayerPayments.md).
