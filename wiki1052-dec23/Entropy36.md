# A matching bound from the distribution of payments

Use the [maximal odd chains](Gaps32.md) of
[lania980 with OpenAI Codex](https://gist.github.com/lania980/9a48976afd8a1b3933863102d2422960#file-unitary-md).
For a unitary perfect n let R be the sum of the binary logs of the
distinct end primes. Write W for the maximum sum of log q in a
matching of distinct paid heads x to distinct odd end primes q
dividing x+1, as in [Matching35](Matching35.md). All logs are binary.

The estimates here are unconditional. They are useful particularly
when the largest end prime has log o(R). In that regime they give
W ≫ R whenever the exponents of the ends are bounded and
a log(a+1) = O(R), where a is the binary exponent of n. The result
also holds with more general average conditions below. In particular
this covers bounded end exponents and a bounded average of the
binary payments per chain, even if a few chains are very long.

## Actual payments

Index the odd chains by i, with head x_i and end

    y_i = 1+2^h_i (x_i−1) = p_i^e_i,
    b_i = log p_i,     H_i = e_i b_i,     R = Σ b_i,     B = max b_i.

Write Y=2^a+1 and A=log Y. Telescoping gives the exact identity

    Y ∏ (x_i+1)_odd = ∏ p_j^e_j.                               (1)

Here the subscript odd removes all factors of two. A paid head
has (x_i+1)/2 composite. Apart from 3 each other head is 2p−1
for an odd prime p. This p is an end base by (1), and its exponent
is at least two by maximality of the chain. Thus removing all
unpaid suppliers reduces each exponent by at most one, leaving

    c_j = e_j − [2p_j−1 is an odd chain head] ≥ 1.

Retain the paid suppliers and a single extra supplier 0 for Y.
For these suppliers put

    m_ij = ν_{p_j}(x_i+1),      m_0j = ν_{p_j}(Y),
    V_i = Σ_j m_ij b_j,        V_0 = A.

The column sums of m are c_j. Ignore rows of zero mass.
Define the nonnegative quantity

    E = Σ_{i,j:m_ij>0} m_ij b_j log(V_i/b_j)
      = A log A + Σ_paid V_i log V_i − Σ_j c_j b_j log b_j.      (2)

Use 0 log 0 = 0. The contribution at a row is its total weight
times the Shannon entropy of the distribution on individual
copies, where a copy of p_j has probability b_j/V_i.

## Fractional matching and entropy

For any set J of targets put r=Σ_{j∈J} b_j. For j in J, use all
suppliers, or any nonempty subset I_j of its suppliers, and put

    z_j = Σ_{i∈I_j} m_ij b_j/V_i,
    D_J = Σ_{j∈J} b_j max(0,−log z_j).

Let W_J denote the best matching to J using these edges, including
the extra supplier if allowed. For r>0,

    W_J ≥ Σ_{j∈J} b_j min(1,z_j) ≥ r 2^(−D_J/r).                (3)

Indeed the fractions m_ij b_j/V_i have row sums at most one.
Divide each column by max(1,z_j). This gives a fractional
matching with the displayed weight. A maximum-weight fractional
matching has an integral optimum. To see this, take an extreme
optimum and inspect its edges with values strictly between zero
and one. On an even cycle one can alternately add and subtract
a sufficiently small amount in either direction. A nonempty
forest instead has a path between two leaves in one component.
Its endpoints have slack and the same perturbation works.
Both possibilities contradict extremality. The second inequality
is Jensen's inequality for the exponential.

One can drop the extra supplier from a matching at cost at most
max_{j∈J} b_j. For all targets and suppliers, write D for D_J.
Then

    W + B ≥ R 2^(−D/R) ≥ R 2^(−E/R).                             (4)

In fact for each j, −log z_j is bounded above by the average of
log(V_i/b_j) over its c_j copies minus log c_j, by the arithmetic
and geometric mean inequality. Taking the positive part still
bounds the result by the sum of the nonnegative costs per copy.
This proves D≤E. For an estimate without the loss B, take all
targets receiving a paid payment and use paid suppliers only
in (3). Their weight r is at least R−log rad(Y). The same proof
gives D_J bounded by just the paid-row terms of the first sum
in (2), even if some targets are also supplied by Y.

## Sufficient conditions and the diffuse alternative

For a bound independent of the detailed factorisation of each
payment, put

    v_i = log (x_i+1)_odd,     d_i = H_i−v_i.

Here i runs over all odd chains, including unpaid ones. We have
d_i>0 since (x_i+1)_odd≤(x_i+1)/2<x_i≤y_i, and Σd_i=A by (1).
Unpaid rows have zero entropy. Replacing v_i by H_i only inside
the logarithm in each copy cost gives

    E ≤ Σ_i H_i log e_i + Σ_i d_i log(A/H_i)
      ≤ Σ_i e_i b_i log e_i + A log A.                          (5)

For the first line, expand A log A + Σ_i v_i log H_i
− Σ_i H_i log b_i. The second uses H_i>1.

Consequently B=o(R) and E=O(R) imply W ≫ R. This includes
Σ e_i b_i log e_i=O(R) and a log(a+1)=O(R). With s odd chains,
R≥log((s+1)!) by distinctness, so a=O(s) suffices for the
second condition. Deleting any fixed number of suppliers and
targets still leaves a matching of weight ≫ R since each deletion
loses at most B. Its cardinality is ≫ R/B. This controls the
total weight in a regime where no one target has positive limiting
share, in contrast to the tightness hypothesis of Matching35.

There is also a test insensitive to exceptional rows of very high
entropy. Put z_j^+ equal to the sum defining z_j using only paid
suppliers, allowing the empty sum. For any C≥1,

    Σ_{j:z_j^+ ≥ 1/C} b_j ≤ C W.                                (6)

In particular W=o(R) forces z_j^+ to tend to zero in probability
when j is sampled with probability b_j/R. Conversely, if some
fixed positive share of R has z_j^+ bounded below, there is a
linear-weight matching regardless of the other payments.
Even with Y included, (6) holds with W+B on the right, so the
same necessary condition holds for all suppliers when B=o(R).
Thus on almost all target weight in a diffuse failure, every
supplier i has V_i much larger than its entire m_ij b_j payment,
and even the sum of these fractions vanishes in probability.

For instance, for any t>0 and C≥1 a useful cut is

    Σ_{j:b_j≥t} c_j b_j
        ≤ Σ_{i:V_i>Ct} V_i + C (W+B) max_{j:b_j≥t} c_j.          (7)

Indeed every target in this range with even one supplier of
mass ≤Ct is counted by (6) with Y included. All other targets
receive all their copies from the large rows. Alternatively,
count just one copy per target and omit the maximum on the
right, replacing the left by Σ_{b_j≥t} b_j. The paid-only
version of this last bound holds with W in place of W+B and
targets restricted to those with a paid supplier. These tests
may be applied at moving cutoffs. The inequalities leave open
highly dispersed payments with vanishing individual fractions.

## Finite replay

The following Python code uses integer arithmetic for all
factorisations and exact rational arithmetic for the fractional
matching bound after replacing logs by integer bit lengths.
It also checks the stated logarithmic bounds numerically.
The assertions use the five known examples as controls.

```python
from fractions import Fraction
from math import log2, prod
from sympy import factorint, isprime

for n in (6,60,90,87360,146361946186458562560000):
    f = {int(p):int(e) for p,e in factorint(n).items()}
    odds = {p**e:p for p,e in f.items() if p != 2}
    heads = sorted(x for x in odds if (x+1)//2 not in odds)
    ends = []
    for x in heads:
        y = x
        while 2*y-1 in odds:
            y = 2*y-1
        ends.append(odds[y])
    Y = 2**f[2]+1
    paid = [x for x in heads if not isprime((x+1)//2)]
    odd = lambda v: v//(v&-v)
    payments = [Y] + [odd(x+1) for x in paid]
    c = {p:f[p]-(2*p-1 in heads) for p in ends}
    assert min(c.values()) >= 1
    assert prod(payments) == prod(p**c[p] for p in ends)
    m = [{int(p):int(e) for p,e in factorint(v).items()}
         for v in payments]
    def best(rows,b):
        states = {frozenset()}
        for row in rows:
            states |= {s|{p} for s in states for p in row if p not in s}
        return max(sum(b[p] for p in s) for s in states)
    def test(b,exact):
        V = [sum(b[p]*e for p,e in row.items()) for row in m]
        W = best(m[1:],b)
        full = best(m,b)
        assert full <= W+max(b.values())+ (0 if exact else 1e-10)
        for start in (0,1):
            z = {p:sum(b[p]*m[i][p]/V[i] for i in range(start,len(m))
                       if p in m[i]) for p in ends}
            frac = sum(b[p]*min(1,z[p]) for p in ends)
            opt = full if start==0 else W
            assert frac <= opt+(0 if exact else 1e-10)
            if exact:
                continue
            r = sum(b[p] for p in ends if z[p])
            D = sum(b[p]*max(0,-log2(z[p])) for p in ends if z[p])
            E = sum(e*b[p]*log2(V[i]/b[p])
                    for i in range(start,len(m)) for p,e in m[i].items())
            assert D <= E+1e-10
            if r:
                assert r*2**(-D/r) <= frac+1e-10
            if start==0:
                A = log2(Y)
                H = [f[p]*b[p] for p in ends]
                d = [v-log2(odd(x+1)) for v,x in zip(H,heads)]
                bound = sum(v*log2(f[p]) for v,p in zip(H,ends))
                bound += sum(t*log2(A/v) for t,v in zip(d,H))
                assert abs(sum(d)-A)<1e-10 and E<=bound+1e-10
                for t in b.values():
                    for C in (1,2,4,8):
                        high = [p for p in ends if b[p]>=t]
                        lhs = sum(c[p]*b[p] for p in high)
                        rhs = sum(v for v in V if v>C*t)
                        rhs += C*full*max(c[p] for p in high)
                        assert lhs <= rhs+1e-10
                print(n,*(round(v,5) for v in (r,W,full,frac,D,E)))
    test({p:Fraction(p.bit_length()) for p in ends},True)
    test({p:log2(p) for p in ends},False)
```

The output columns are n, R, W, the optimum including Y, the
fractional lower bound including Y, D and E.

```
6 1.58496 0 1.58496 1.58496 0.0 0.0
60 2.32193 0 2.32193 2.32193 0.0 0.0
90 1.58496 0 1.58496 1.58496 0.0 0.0
87360 6.02237 0 3.70044 3.16895 5.79272 5.79272
146361946186458562560000 23.0444 7.36632 14.13451 10.79026 29.87786 39.79409
```
