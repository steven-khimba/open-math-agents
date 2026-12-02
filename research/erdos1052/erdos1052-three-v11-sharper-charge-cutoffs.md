# Sharper cutoffs for the six bounded transfers of the sole $3^{11}$ core

For the [remaining sole $3^{11}$ phases](erdos1052-three-v11-final-phase-anchors.md), write $a=v_2(n)$ and let a charged simple row mean a row supplying at least one copy of $3$. The [existing abundance gaps](erdos1052-three-v11-charge-localisation.md) and [six-copy gap](erdos1052-three-v11-six-small-charges.md) give the following bounds on the rows supplying the first six copies. The cutoffs include their endpoints.

| Copies supplied | Odd prime $a$ | Power-of-two $a$ |
|---|---:|---:|
| At least three | $717$ | $820$ |
| At least four | $6561\,2^{31}$ | $10\cdot6561\,2^{28}$ |
| At least five | $6\cdot6561\,2^{40}$ | $6561\,2^{43}$ |
| At least six | $2^{82}$ | $3\cdot2^{81}$ |

In particular, for all still-possible power-of-two phases $a=2^t$ with $t\ge63$, every simple seed root lies above the six-copy cutoff. Therefore exactly one seed root is charged and it supplies either one or two copies. For odd prime phases the analogous seed-root classification applies whenever $a\ge\lceil2^{81}/k\rceil$, where $k=5,1,3,3$ for $a\equiv1,5,7,11\pmod {12}$, respectively. If $a\equiv1\pmod6$ there are no charged seed roots, and if $a\equiv5\pmod6$ there is exactly one, supplying one copy.

## Deletion bound and exact comparisons

The total simple charge is $B=7$ in the odd prime phase and $B=8$ in the power-of-two phase. If at least $m$ copies are already known below a lower cutoff, then above any larger cutoff $H$ there are at most $B-m$ charged rows. Delete those rows and their simple ancestors, as in the original [deletion argument](erdos1052-three-v11-charge-localisation.md#the-deletion-argument). The retained forest has relative abundance deficit at most

$$
2^{-a}+\frac{2(B-m)}{H+1}.
$$

The retained forest obeys the required conditions on small rows and the supply restriction at $5$. At each cutoff apply the corresponding verified gap. The relative radii for the first three gaps are $2^{-5}/W,2^{-40}/W,2^{-52}/W$, with $W=6561/4096$, and the six-copy radius is $2^{-80}$. For the first cutoff use $m=0$ and for the remaining cutoffs use $m=3,4,5$, respectively, by induction. The exact comparisons below use $a\ge1259$ in all remaining phases.

For odd prime $a$, every simple seed root is $q=2ja+1$ for an integer $j\ge1$ and has $\operatorname{ord}_q(2)=2a$. Thus $2^{(q-1)/2}\equiv(-1)^j\pmod q$. The quadratic character of $2$ implies $q\equiv3$ or $5\pmod8$ for odd $j$, and $q\equiv1$ or $7\pmod8$ for even $j$. Requiring also $q\not\equiv0\pmod3$ gives the four lower bounds $j\ge k$ above. The threshold $a\ge\lceil2^{81}/k\rceil$ yields $q>2^{82}$, and the [seed parity rule](erdos1052-three-v11-charge-localisation.md#the-deletion-argument) applies with at most one copy remaining above the cutoff.

For $a=2^t$, every simple seed root satisfies $q\equiv1\pmod{2^{t+2}}$ by the [seed order argument](erdos1052-three-v11-final-phase-anchors.md#the-forced-rows-and-their-suppliers). This places all roots above $3\cdot2^{81}$ for $t\ge81$. For $63\le t\le80$ one can test $2^{2^t}\equiv-1\pmod q$ for every $q=1+j2^{t+2}$ at or below the cutoff. The only possible hit stages are $63,66,71,73$, already excluded by the [certified Fermat screen](erdos1052-three-v11-fermat-stage-screen.md). The seed parity rule and the two remaining copies then give exactly one charged seed root.

```python
from fractions import Fraction

W = Fraction(6561, 4096)
radii = [1 / (W * 2**k) for k in (5, 40, 52)] + [Fraction(1, 2**80)]
for total, cutoffs in (
    (7, [717, 6561 * 2**31, 6 * 6561 * 2**40, 2**82]),
    (8, [820, 10 * 6561 * 2**28, 6561 * 2**43, 3 * 2**81]),
):
    for known, cutoff, radius in zip((0, 3, 4, 5), cutoffs, radii):
        assert Fraction(1, 2**1259) + Fraction(2 * (total - known), cutoff + 1) < radius

for a, lower in ((1, 5), (5, 1), (7, 3), (11, 3)):
    def residue_allowed(j):
        q = 2 * a * j + 1
        return q % 3 != 0 and q % 8 in ((3, 5) if j % 2 else (1, 7))

    assert not any(residue_allowed(j) for j in range(1, lower))
    assert residue_allowed(lower)

H = 3 * 2**81
hits = {}
for t in range(63, 81):
    stride = 2**(t + 2)
    for q in range(1 + stride, H + 1, stride):
        if pow(2, 2**t, q) == q - 1:
            hits.setdefault(t, []).append(q)
assert hits == {
    63: [1328165573307087716353],
    66: [4457323664018586376077313],
    71: [6450752615599935361908737],
    73: [188894659314785808547841],
}
```
