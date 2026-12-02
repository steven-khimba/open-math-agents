# Repeated rows in fixed sets at width nine

In a hypothetical unbounded-transfer family at residual width nine, the [fixed-set reduction](erdos1052-width9-fixed-frontier.md) gives exactly five fixed rows after taking a subsequence. The [local four-repeat proof](erdos1052-width8-four-repeats.md) still excludes a closed component consisting of four repeated rows, since it uses their closed cancellation identity and capacities and places no restriction on the rows outside the component.

## Five fixed repeated rows are strongly connected

Let $S$ be a fixed closed set of five repeated rows. Every row sends an odd prime factor of its successor to another row. Thus a terminal strongly connected component cannot have just one row. A terminal pair is impossible by the [closed mutual-pair calculation](erdos1052-bounded-denominator-finiteness.md#classifying-the-bounded-two-row-part), and a terminal component of four repeated rows is impossible by the local four-repeat proof. It remains to rule out a terminal triple $T$.

The [local triple classification](erdos1052-width7-fixed-triple.md#three-repeated-rows), through the step before the forest exclusion, gives an exterior deficit product $D_T\in\{7,15\}$. If $D_T=7$ then the bases of $T$ include 3 and 7. If $D_T=15$ they include 3 and 5. Neither of the two repeated rows outside $T$ can send exclusively to $T$. For $D_T=7$, such a row $a^e$ would satisfy $a^e+1=2^c\cdot7$, and the primitive order at 7 forces $e=3$. The alternating quotient $a^2-a+1=7$ then forces $a=3$, already occupied. For $D_T=15$, the primitive receiver could only be 5 and forces $e=2$. An even exponent cannot supply 3, so its only possible odd output is one copy of 5. This again makes $a=3$.

Consequently the two outside rows $A=a^e,B=b^f$ send to each other. [Reciprocity](erdos1052-k3-all-repeated-exclusion.md) forces both costs to equal one. Write
\[
 A+1=2C b^h,\qquad B+1=2E a^j,
 \qquad CE\mid D_T,\quad h\le f,\quad j\le e.
\]
If both receiving inequalities are strict, multiplication gives $ab<4CE\le4D_T$. The smallest possible distinct outside bases are 5 and 11 for $D_T=7$, or 7 and 11 for $D_T=15$. Both cases violate the bound. After relabelling take $h=f$. Eliminating $B$ gives
\[
 a^e+2C+1=4CEa^j,
 \qquad a^j\mid2C+1.
\]
If $D_T=7$ then $C=7$ is forced, since $C=1$ gives $a\mid3$. Now $a^j\mid15$ and $a\ne3$ give $a=5,j=1$. Then $E=1$ gives $B=9$, with occupied base 3.

If $D_T=15$ then $C=1$ is again impossible. For $C=3$ or $15$ we obtain $a=7$ or $31$, respectively. Both bases are $3\bmod4$ and cannot supply 3 at cost one, because that cost requires an even exponent at those bases. For $C=5$ we get $a=11,j=1$. The equation reduces to $11^{e-1}=20E-1\in\{19,59\}$, which is impossible. This excludes every proper terminal component, so $S$ is strongly connected.

## The all-high case with at least three singleton rows

Call a row singleton when it has exactly one odd recipient and branching otherwise. If every row has dyadic cost at least two, no arrows are mutual by high-row reciprocity. Every singleton base is Mersenne. By the [Mersenne singleton-edge theorem](erdos1052-width8-three-repeats.md#a-singleton-edge-between-mersenne-bases), there is at most one arrow between singleton rows, namely $27\to7$.

Every singleton's recipient is $1\bmod3$. Indeed the odd output from a Mersenne base $m$ is $(m^e+1)/(m+1)$, which is $1\bmod3$ for $m=3$ and for $m\equiv1\pmod3$. If the output is a power of its recipient, its exponent is odd by the square case of [Bennett and Levin's Proposition 1](https://arxiv.org/pdf/1312.4037). Thus the recipient is $1\bmod3$ as claimed. Conversely an odd row with base $1\bmod3$ cannot supply 3.

There cannot be five singleton rows, since more than one arrow would join singleton rows. With four singleton rows at least three would supply the only branching row. It could not send to any of those three, leaving at most one recipient, a contradiction.

Suppose there are three singleton rows and two branching rows. If $27\to7$ occurs between singletons, the two other singleton arrows must target the branching rows. If they target different rows, both branching bases are $1\bmod3$. Every row other than the row at 3 would then have base $1\bmod3$, contradicting the required input at 3. If both target the same branching row, that row cannot return to either supplier. It also cannot supply 3 because its base is $1\bmod3$. Only the other branching row remains as a possible recipient, again impossible.

Hence all three singletons target the two branching rows. Both branching rows must receive such an arrow, since otherwise the one receiving all three could have at most one recipient. In particular neither branching row has base 3, and base 3 could not occur as a singleton either, since it would have no supplier. Neither branching base is Mersenne, since its singleton supplier would otherwise have to be 3. Name the branching rows $A,B$ so that two singletons $S_1,S_2$ supply $A$ and $S_3$ supplies $B$. Reciprocity leaves only $B,S_3$ as possible recipients for $A$, which must use both. Each of $S_1,S_2$ must receive an arrow from $B$, and $B$ has no other available recipients. Thus the surviving graph has exactly the arrows
\[
 S_1,S_2\to A,\qquad S_3\to B,\qquad A\to B,S_3,\qquad B\to S_1,S_2.
\]
All five bases are $1\bmod3$ and the cost of each row is odd, by reduction of its successor modulo three. This leaves an explicit local system for the three-singleton case.

## Four repeats and one simple row with a closed repeated triple

Suppose the fixed five rows have four repeats, one simple row, and a terminal component $T$ of three repeats. Use the same local triple classification as above. The existing [ordered replay](erdos1052-four-row-transfer-replay.py) at width three gives the only repeated tuples $(9,49,125)$ for $D_T=7$ and $(27,49,125)$ for $D_T=15$. Both contain the bases $3,5,7$.

The fourth repeated row $A=a^e$ must supply the simple row $s$. If it does not, it would have to send solely into $T$, already excluded above by the primitive order and the occupied base 3. Write $A+1=2^c sU$ and $s+1=2^d a^j V$, with $UV\mid D_T$ and $j\ge0$. If $j>0$, reciprocity gives $c=d=1$, and substitution gives $a^j\mid2U+1$. For $D_T=7$ this requires an occupied base 3 or 5. For $D_T=15$, the options $U=1,3$ give occupied bases 3 or 7, and $U=15$ gives $a=31$, which cannot supply 3 at cost one. The option $U=5$ gives $a=11$, $j=1$ and $11^{e-1}=20V-1\in\{19,59\}$, impossible. Hence $j=0$.

If $e$ is even then $s\equiv1\pmod4$, so $d=1$ and $s=2V-1$. At $D_T=7$ only $V=7$ can then give an unoccupied odd prime, yielding $s=13$, $U=1$, $A=25$ with occupied base 5. At $D_T=15$ only $V=15$ can give an unoccupied prime, yielding $s=29$, $U=1$, $A=57$, which is not a prime power. Thus $e$ is odd.

### The case $D_T=7$

When $U=1$, $a$ is Mersenne and $s=(a^e+1)/(a+1)$. If $V=1$, the Mersenne singleton-edge theorem gives $a=3$, occupied. If $V=7$, then $s\equiv-1\pmod7$. A Mersenne base other than the occupied base 7 is $1$ or $3\bmod7$. At residue 1 the alternating quotient is $1\bmod7$. At residue 3 the quotient condition requires $3^e\equiv2\pmod7$, which forces even $e$. Both cases are impossible.

It remains that $U=7$ and $V=1$, so $s$ is Mersenne. If $a+1$ has a factor $s$, the primitive receiver 7 forces $e=3$ and $a^2-a+1=7$, with occupied base 3. If $a+1$ has factor 7, it is exactly $2^c 7$, and the quotient $(a^e+1)/(a+1)$ is $s$. Its residue modulo four rules out $c=1$, and $c=2$ gives the composite base 27. For $c\ge3$ the quotient is larger than $a$ and its residue modulo $2^c$ gives $e\equiv-1\pmod{2^c}$. The [local Fermat-prime sieve](erdos1052-terminal-mersenne-sieve.md) excludes the Mersenne baseline factor 7, whose index is only 3. If instead $a+1$ is a power of two, then $a$ is Mersenne and its order modulo 7 must be six, since its possible residues are 1 and 3. Therefore $3\mid e$. Distinct primitive receivers at every nontrivial divisor of $e$ force $e=3$ or $9$. For $e=3$ the quotient is $3\bmod4$ while $7s$ is $1\bmod4$. For $e=9$, the factor $a^2-a+1$ of the quotient must be 7, because the receiver $s$ has order 18 and cannot occur in that factor. Again $a=3$, occupied.

### The case $D_T=15$

Here $s$ is the only possible primitive receiver at order $2e$, since the others are 3 and 5 and $e$ is odd. The primitive orders at the nontrivial divisors of $e$ force $e$ to be prime. A factor 3 or 5 in the quotient $(a^e+1)/(a+1)$ would have to come from $a+1$, since neither can have order $2e$. This would spend at least two copies, whereas $15$ permits one. Hence
\[
 a+1=2^c U,\qquad s=\frac{a^e+1}{a+1}=2^d V-1.
\]

If $U=1$, $a$ is Mersenne, $a\equiv1\pmod3$ and $s\equiv1\pmod3$. Thus $V=1$ or $5$. The first case is a singleton Mersenne edge and would require the occupied base 3. In the second, $s\equiv-1\pmod5$. The Mersenne base $a$ is $1$ or $2\bmod5$. The first residue gives $s\equiv1\pmod5$ and the second would require $2^e\equiv1\pmod5$, impossible for odd $e$.

If $U=3,V=5$, then $a\bmod5$ is one of $0,1,2,3$ from $a+1=3\cdot2^c$. Residue 0 makes $a$ the occupied base 5. At residues $1,2,3$, the condition $s\equiv-1\pmod5$ respectively gives $1\equiv-1$, $2^e\equiv1$, or $3^e\equiv0\pmod5$, all impossible. For $U=3,V=1$, $c=1$ gives the occupied base 5. The [local calculation at 11](erdos1052-k3-higher-cost-primitive.md#the-only-surviving-shape-has-two-terminal-simple-rows) excludes $c=2$, and the [local sieve at baseline 3](erdos1052-terminal-mersenne-sieve.md#the-branch-r3) excludes $c\ge3$.

If $U=5$, primality of $a=5\cdot2^c-1$ away from the occupied base 3 forces $c$ even. Then $a\equiv1\pmod3$, excluding $V=3$ because $s\equiv1\pmod3$. The only cases left are $U=5$ or $15$ with $V=1$. Here $c=1$ would give $s\equiv1\pmod4$, contradicting that $s$ is Mersenne. For $c\ge2$ the Mersenne quotient exceeds $a$ and gives $e\equiv-1\pmod{2^c}$. If $c\ge8$, reduction modulo 257 gives
\[
 (U2^c-1)(2^d-1)\equiv1\pmod{257},
\]
since the source base and its successor are both nonzero modulo 257 and $e\equiv-1\pmod{256}$. No residues of $c\bmod16$ and odd $d\bmod16$ satisfy this test. For $2\le c\le7$, the surviving prime bases are $19,79$ for $U=5$ and $59,239,479$ for $U=15$. The exact residue checks below exclude each. This eliminates the terminal triple of repeated rows from the four-repeat, one-simple case.

```python
from math import gcd, isqrt
from runpy import run_path

replay = run_path('erdos1052-four-row-transfer-replay.py')
for deficit, expected in [(7, (9, 49, 125)), (15, (27, 49, 125))]:
    rows, _ = replay['residuals'](deficit, width=3, tighten=True)
    assert [row for row in rows if all(x != replay['BASE_OF'](x)
                                      for x in row)] == [expected]

for U in (5, 15):
    for c in range(16):
        a = (U * pow(2, c, 257) - 1) % 257
        if a == 0:
            continue
        for d in range(1, 16, 2):
            assert a * (pow(2, d, 257) - 1) % 257 != 1

moduli = {19: 17, 79: 257, 59: 17, 239: 257, 479: 17}
tested = set()
for U in (5, 15):
    for c in range(2, 8):
        a = U * (1 << c) - 1
        if any(a % p == 0 for p in range(2, isqrt(a) + 1)):
            continue
        m = moduli[a]
        tested.add(a)
        constraint = gcd(1 << c, m - 1)
        for e in range(1, m - 1, 2):
            if (e + 1) % constraint:
                continue
            for d in range(1, m - 1, 2):
                assert (pow(a, e, m) + a + 2 - (a + 1) * pow(2, d, m)) % m
assert tested == set(moduli)
```

## Four repeats and one simple row with a closed mixed triple

The other possible three-row terminal component contains two repeated rows and the simple row. The [local classification of two-repeat triples](erdos1052-width8-three-repeats.md#the-repeated-graph-must-be-strongly-connected) leaves $(13,25,49)$ with deficit 7 or $(7,9,125)$ with deficit 25.

At deficit 7, an outside row sending solely into the triple must be 27 by primitive order and the cubic quotient. This spends the one available copy of 7. The remaining outside repeat can then send only to 3, which cannot be its primitive receiver. At deficit 25, an outside row sending only into the triple has sole recipient 5. Primitive order requires exponent two and the odd part is 5 or 25. The row would be 9 or 49, each having an occupied base. Hence in either case the two outside rows supply each other, and reciprocity makes both costs one.

Use the earlier mutual-pair calculation with $CE\mid D_T$. Both capacities cannot be strict because the smallest two distinct outside bases have product at least $3\cdot11>4\cdot7$ or $11\cdot13>4\cdot25$. After relabelling, $a^j\mid2C+1$ and $a^e+2C+1=4CEa^j$. At deficit 7, $C=1$ gives $a=3$, $j=1$ and $E\in\{1,7\}$. This would make $B=5$ or 41, each simple. For $C=7$ the occupied base 5 is excluded, so again $a=3,j=1,E=1$ and $B=5$. At deficit 25, $C=1$ would require the occupied base 3. If $C=5$, then $a=11$, $j=1$ and $11^{e-1}=20E-1\in\{19,99\}$. If $C=25$, then $a=17$, $j=1$ and $17^{e-1}=97$. Both are impossible, excluding the mixed triple.
