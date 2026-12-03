# Seed-order cuts at the 43-prime later-reservation witness

Assume the fixed 43-prime prefix in witness69.json occurs in an actual
odd solution at c=3^11, after removing a good seed root r with
v_2(r+1)=2 and reserving its bad child s. The companion bounds put any
remaining unbounded lane at prime a=p>2^112, with at least two seed roots,
all good (1 modulo 3). The prefix exhausts the ordinary 3-charge and ends
in seven good active slots. Let A be their product and H=sA. Every old
active slot is below 2^94 and therefore cannot be a seed root for
p>2^112, because a true root has multiplicative order 2p for base 2.

With no additional retained prime, all active slots would be children
of the erased root. Then r=4H−1, which is divisible by 157 and larger
than 157. With exactly one new prime t, it must be a true seed root.
It and all its children are good. Thus v_2(t+1) is odd by reduction
modulo 3, and since a true seed root is 1 or 3 modulo 8, its valuation
is exactly one. Write t=2D−1 for a subset product D of the seven slots.
Its residue 1 modulo 8 requires D≡1 modulo 4. The other root is
r=4H/D−1. The two order congruences p|t−1 and p|r−1 give
p|gcd(D−1,2H−1). Indeed D≡1 modulo p, and after multiplying the
second congruence by D and dividing by 2, its residue is 2H−1.
The 63 nonempty possible subsets give only the gcd values 3 and 93.
Therefore p>31 is incompatible with these two root orders.

With exactly two new retained primes, if both are roots, their shifts
each have 2-valuation one, and their children and the children of r
partition the slots other than the fixed reserve s. Hence
2^p=3 times the three roots' product minus one is at most 48H, yielding
p<565. Otherwise there is exactly one new root t and one new prime u
with an ordinary supplier. Write u=2^b E−1, where E is a product of
previously active slots. Since all old vertices are smaller than u,
u must be directly supplied by r or t.

If u is supplied by t, then t+1=2uU for another slot subset product U.
The root r is determined by the remaining slots. The equation for the
seed becomes 2^p=2^(b+1) C−D, with C=3rEU and D=3r(2U+1)+1.
The disjoint slot products give C≤12H and D≤36H+1. If u is supplied
by r, then r+1=4suR, where R is a disjoint slot subset product, and
t is determined by the remaining slots. This gives
2^p=2^(b+2) C−D with C=3tsER and D=3t(4sR+1)+1, under the same bounds.
Writing k=b+1 or b+2, if k>v_2(D), then p=v_2(D)<565. Otherwise
2^p<C·2^k<2^(563+565), so p<1128. Thus a large exponent requires
at least three distinct new retained ordinary primes.

More generally, an unbounded p cannot have a uniformly bounded suffix
in this fixed prefix. There is also an elementary 2-adic proof of this
bounded-cardinality assertion using just the tame seed. In a hypothetical
sequence, fix the finite rooted forest shape and the bounded powers of 3
occurring in the shifts. For each of its finitely many vertices pass to
a subsequence on which the 2-valuation is constant or tends to infinity.
By induction upwards each vertex has an integer 2-adic limit. If its
2-valuation tends to infinity, the limit is −1. With constant valuation
its shift is a fixed integer multiple of the product of its children,
so its limit is an integer as well. The identity
2^p+1=3·(product of seed roots) then forces a signed integer to be 1/3
in the 2-adic integers, which is impossible. This does not rely on the
abundance target.

Run `python3 check_witness69.py` for prime certificates and
`python3 check_witness69_order.py` to replay the explicit slot and gcd
checks. The order cuts do not alone bound the size of the new suffix.

## Quantitative suffix bound

Let k count all new retained ordinary vertices and b_i their
2-valuations. There is a direct upper bound p≤(565+k)·2^k. For an
integer L≥1, evaluate the actual supplier forest over the integers,
replacing every new vertex with b_i≥L by −1 rather than evaluating
its shift identity. Compute the erased root with its fixed 2-valuation
two. Each result is odd and is congruent to the original vertex modulo
2^L. Let R_L be the product of the resulting seed-root integers.
The seed identity gives

    3R_L − 1 ≡ 2^p  (mod 2^L).

The left side is a nonzero integer. At a retained vertex with b_i<L,
the absolute value of the evaluated prime is at most 2^(b_i+1) times
the product of the absolute values of its children. The replaced
vertices contribute absolute value one. By unique supply, the fixed
slots and s occur at most once in the root trees. Thus
|R_L|≤8H·2^(k+Σ_{b_i<L} b_i), and using H<2^559 gives

    min(p,L) ≤ 565+k+Σ_{b_i<L} b_i.

Set C=565+k and arrange the b_i<p in nondecreasing order. Taking L=b_i
shows b_i≤C+Σ_{j<i} b_j, including when valuations coincide. Induction
bounds the partial sums by C(2^i−1). Taking L=p shows p≤C·2^k.
For p≥2^112, the bound is false for k=102 and every smaller k, so at
least 103 new retained ordinary vertices would be required.

The same truncation works for any tame seed with a fixed nontrivial
odd multiplier in front of its root product. If that multiplier is one,
an anchored root with fixed b≥2 or a fixed odd multiplier ≥3 in its own
shift also ensures the evaluated root product cannot equal one, provided
L is larger than the fixed b. Its evaluated shift is a nonzero multiple
of 2^b times that odd multiplier, so the evaluated root cannot be 1 or
−1. For example, the anchored bad Fermat seed root with r+1=6P gives
the same doubling bound for its exponent a=2^t, with constants adjusted
for the initial fixed vertices and the choice of L>1.
