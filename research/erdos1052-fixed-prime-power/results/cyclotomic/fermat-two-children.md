# Two pure descents from a charged Fermat root

Take a pure Fermat branch \(a=2^t\) for a core \(3^e\), with \(e=11,13,19\). Let \(r\) be a Fermat root of charge \(J=v_3(r+1)>0\). Suppose it has two distinguished ordinary children \(p,q\) and the product of its other ordinary children is \(D\), with \(D=1\) if there are none. Using \(r\equiv1\pmod{2^{t+2}}\) and \(v_2(r+1)=1\), set
\[
 M=3^J D,\qquad x=-p,\quad y=-q.
\]
Then \(Mxy\equiv1\pmod{2^{t+1}}\). This is an equation in odd residues, independent of the sizes of the two children.

## What a pure high descent forces on its bits

If \(p+1=2^g p'\), then \(-p=1+2^g(-p')\). Thus a pure descent reads the successive 1 positions of the binary expansion of \(-p\) in the 2-adic integers. The initial 1 is at bit 0 and the next gap is \(g\). Since an uncharged high vertex and its pure high child are both \(1\pmod3\), the gap is odd. Actual vertices represented by 1 positions through position \(n-1\) exceed 19 if the starting prime exceeds \(19\cdot2^{n-1}\), by iterating \(p'>p/2^g\).

For these three cores, fixed ordinary 7 is unavailable as a child of a high binary vertex. Ordinary 5 is likewise unavailable. In the \(3^{11}\) branch this uses the mandatory 19, which already supplies 5, and in the other two branches 5 belongs to the fixed core. Therefore each high vertex has residues in \(\{1,2,3\}\) modulo 5 and \(\{1,2,3,4,5\}\) modulo 7. These exclude both the zero prime residue and the residue whose shift would duplicate the supply of 5 or 7. On reading a new 1 at gap \(g\), a predecessor residue modulo \(s\in\{5,7\}\) must be \(2^{-g}(p+1)\bmod s\). We keep all possible start residues, then propagate these exact finite sets.

A finite pure descent ending at a Mersenne leaf can be continued formally with the value 1, which remains fixed under the unit-gap recurrence and passes both residue tests. This is equivalent to filling with 1 bits beyond that leaf. In particular a genuine finite leaf does not justify deleting its remaining bits. Under the high-start hypothesis, any actual step represented within the stated precision stays high.

## Exact finite exclusion at \(D=1\)

Run `python3 check_fermat_two_children.py` from this directory. The standard-library replay starts with \(x=y=1\pmod2\) and extends one bit at a time. For a state satisfying \(Mxy\equiv1\pmod{2^n}\), adjoining bits \(u,v\in\{0,1\}\) to \(x,y\) preserves the congruence modulo \(2^{n+1}\) exactly when
\[
 v\equiv u+\frac{1-Mxy}{2^n}\pmod2.
\]
This follows by expanding \(M(x+2^n u)(y+2^n v)\); both linear coefficients are odd. Every valid pair therefore follows one branch of the traversal. The only other prunings enforce the gap parity and the predecessor-residue sets above. No root residue screen is needed.

| Root charge \(J\) | First exhausted precision at \(D=1\) | Peak states |
| ---: | ---: | ---: |
| 1 | 22 | 8 |
| 2 | 44 | 24 |
| 3 | 43 | 12 |
| 4 | 23 | 10 |
| 5 | 30 | 10 |
| 6 | 24 | 13 |
| 7 | 23 | 6 |
| 8 | 19 | 10 |
| 9 | 46 | 18 |
| 10 | 38 | 20 |
| 11 | 15 | 4 |
| 12 | 15 | 6 |
| 13 | 47 | 12 |
| 14 | 34 | 8 |

Consequently, if \(t+1\) is at least the indicated precision and both starting children exceed \(19\cdot2^{n-1}\), the two branches cannot both be pure and uncharged through the first \(n\) visible bits. The maximum binary-side charge across all three cores is 14, so \(t\ge46\) supplies enough bits for every possible \(J\). A sufficient condition excluded by the replay is that both descend through \(n-1\) pure uncharged steps or finish at a pure uncharged leaf before then. At most \(n-1\) steps can be read in \(n\) bits. A charged or mixed vertex before completion of that reading is outside this certificate.

This conclusion complements the fork result in [the Fermat-root note](fermat-root-forks.md). Two escaping children do not by themselves resolve the situation. At \(D=1\), however, they need an additional charge or attachment on at least one branch within a uniform finite number of steps. A mixed vertex on an escaping branch can use a fixed side child instead of creating a third escaping branch.

## General density bound for arbitrary \(D\)

Even without the mod-7 constraints, the mod-5 graph bounds the number of admissible signed prefixes. In the high descending orientation, residue 1 only loops with gaps \(1\pmod4\), residue 2 moves to 1 with gaps \(3\pmod4\), and residue 3 either loops with gaps \(3\pmod4\) or moves to 2 with gaps \(1\pmod4\). Thus there are at most two nonloop transitions. A prefix is specified by its finite gap word of total length at most \(n-1\) and by trailing zeros up to length \(n\).

Give a gap of length \(g\) weight \(u^g\), where \(u=5/7\). The two gap weight sums are
\[
 S_1=\frac{u}{1-u^4}=\frac{1715}{1776}<1,\qquad
 S_3=\frac{u^3}{1-u^4}<1.
\]
For initial mod-5 state 1, the sum of weights of all finite valid walks is \(C_1=(1-S_1)^{-1}\). For initial state 2 it is \(C_2=1+S_3C_1\), and for initial state 3 it is \(C_3=(1+S_1 C_2)/(1-S_3)\). Their sum \(C\) is less than 76 by exact arithmetic. Each walk of total length at most \(n-1\) contributes at least \(u^{n-1}\), so the number of admissible \(n\)-bit prefixes is at most \(C(7/5)^{n-1}\). Counting walks from multiple initial residue states only enlarges the bound.

The products of two such prefixes therefore occupy at most a fraction
\[
C^2\left(\frac{49}{50}\right)^{n-1}
\]
of the \(2^{n-1}\) odd residues modulo \(2^n\). Inversion and multiplication by a fixed unit \(3^{-J}\) preserve the count, so this is also a bound on the fraction of side-product residues \(D\) fitting the pair at precision \(n\). In particular the odd positive integers \(D\) admitting a pair of indefinitely pure high descents form a set of upper natural density zero. For every fixed \(n\) those integers belong to the stated finite union of residue classes, whose relative upper density tends to zero as \(n\) increases. This does not control whether an individual side product belongs to the exceptional set or how the side products of actual witnesses are distributed.

## Three branches and finitely many attachments

The shared forbidden ordinary primes strengthen the prefix bound in the three pure Fermat branches. Use residue moduli \(5,7,13,17\) for \(e=11,13\), and \(5,7,11,13\) for \(e=19\). In each case 13 is unavailable. For \(e=11\) its shift would supply core prime 7, and for the other two cases it is in the core. The additional modulus 17 or 11 is a core prime in the indicated cases. As before, 5 is already supplied by 19 in the \(3^{11}\) branch. Each high vertex is therefore neither 0 nor \(-1\) modulo every chosen prime. Residue tuples are advanced by \(r\mapsto2^{-g}(r+1)\) in the appropriate coordinates, allowing positive odd \(g\).

Use the weight \(u=4/5\). If \(P\) is the least common multiple of 2 and the orders of 2 in the chosen moduli, the weight of all gaps in one odd class \(g\in[1,P-1]\) is
\[
 \frac{4^g5^{P-g}}{5^P-4^P}.
\]
This defines a finite nonnegative rational transition matrix \(A\), with each row indexed by one residue tuple. The script \(\texttt{check\_fermat\_density.py}\) finds and verifies a positive integer vector \(v\) satisfying \(Av\le v-\mathbf1\) by exact integer arithmetic. Induction yields \(\sum_{k=0}^h A^k\mathbf1\le v\) for every \(h\). Hence the weight sum of all finite walks from all start residues is bounded by the sum of the entries of \(v\).

| Moduli | States | Sum of weights certifying the bound |
| --- | ---: | ---: |
| \(5,7,13,17\) | 2,475 | 124,575 |
| \(5,7,11,13\) | 1,485 | 36,140 |

For either choice, put \(C=\sum_i v_i\). The permitted prefix count is at most \(C(5/4)^{n-1}\). Products of **three** such prefixes occupy a fraction at most \(C^3(125/128)^{n-1}\) of the odd residue classes. Thus three pure high branches also give a density-zero restriction on the odd side product. The count excludes a product only when its required residue does not appear, so the estimate alone does not exclude any prescribed side product.

The growth bound persists if each of the branches has only a bounded number of attachments from a fixed finite set. Along a descent with a single high child, write the signed recurrence as \(x_i=1+2^{g_i}d_i x_{i+1}\), where \(d_i\) records the low ordinary side-child product and the 3-charge. A finite list of these gaps and multipliers determines \(x_0\) modulo \(2^n\) once the accumulated gap length reaches \(n\). A last unresolved gap can be represented by stopping the list and padding the implied residue to length \(n\). This is an affine expansion of the residue and does not presume that the gaps remain literal 1-position gaps across a mixed step.

If there are at most \(k\) exceptional steps per branch, treat both such a step and the one immediately before it as unrestricted. The preceding gap may be even when its child is charged. The others belong to at most \(2k+1\) pure uncharged walks. If the exceptional multipliers range over a fixed finite set \(\mathcal D\) including 1, an unrestricted step has total weight at most \(E=|\mathcal D|u/(1-u)\). The weight bound increases to at most \(\sum_{j=0}^{2k} C^{j+1}E^j\), a constant independent of \(n\). The exponent \(5/4\) and the triple-product decay factor \(125/128\) remain the same. In the fixed-core setting, a bounded low-prime cutoff bounds the ordinary side attachments, and the total 3-charge bounds the other exceptional steps. For any fixed \(n\), sufficiently large starting primes ensure that all vertices read in the expansion are high, since their successive multipliers divide a fixed odd product times \(2^{n-1}\). This gives a density restriction for three high descending paths until an additional high fork.
