# The singleton at determinant three

**Paper result with arithmetic certificates.** Suppose the nonunit compressed component has one repeated base q of net indegree three and any other repeated component is the separate pair 9,5. Then the only solution is Wall's number 146361946186458562560000. This is the singleton case of [Shapes](Shapes.md). It allows arbitrary exponent e≥3 at q and arbitrary binary exponent a.

## Locating q

By [Anchor](Anchor.md), q<3·10^14 log 6<2^49. Put h=1 if the q group pays a copy to the pair and zero otherwise. The q group has abundance 2^C 3^h / q³, so C≤147. The binary group pays three copies of q, implying 2^a+1≥q³. No more than 150 simple rows can pay q, since at most C belong to its own group and at most three to the binary group. Their distinct values are 2kq−1. By the path estimate of [Square](Square.md), together with their simple ancestors they contribute at most

    (1+log 150)/(q−1) < 7/(q−1)

in log abundance. This bound counts paths with multiplicity and therefore remains valid if they meet.

Include all possible q≤200. For larger q apply the same visible prefix argument through 2q−2. With visible abundance A, b roots, remaining pair debt d and ceiling L equal to 2 or 3/2, the horizon is now

    H=floor((2b+26+2d)/(1−A/L))+1.

Indeed if 2q−2>H, the paths paying q cost less than 14/H, other paths at most (2b+8+2d)/H and the repeated row plus seed less than 4/H. Thus the next simple row is forced through H unless 2q−2≤H. At a complete prefix assign i roots to the q group with product P, including an extra factor of 3 in P if this group makes an unseen payment to the pair. Then for j equal to the unseen dyadic cost,

    t=P 2^j=q³(1+1/q^e) A_unseen,

where A_unseen accounts for unseen simple rows of the q group. In particular j≥1 and q³<t<2q³. At the final cutoff we have

    log(t/q³) ≤ 1/q³ + (i+12)/(q−1).

The program checks b+13≤q/2 at the lower end of each search interval. Applying exp(x)−1≤2x for x between zero and one half to a third of the log bound gives 0≤floor(t^(1/3))−q≤i+13. All cube roots are verified by integer inequalities.

## Exact enumeration of the q group

Fix q and h. There is only one possible C from 1<T=2^C 3^h/q³<2. If the pair is present require (4/3)T<2. Enumerate group rows in increasing order of full power, exactly as for [the singleton at determinant two](Square.md). The state records current abundance A, residual cost c, simple roots, copies of q paid so far, residual group payment to 3, and e once chosen. Before equality the next row must be at most floor(c/(1−A/T))+1. If this row is the repeated power choose e≥3 plus the number already paid. Until it is chosen, a simple row has only the numerical bound on how many copies of q its successor can contain. After the choice, require at most e−3 total. The pair's external 3 is available at most once if h=1. Without the pair, a simple 3 is an ordinary root and can be used freely once.

Incoming edges from the repeated row itself need not be checked in this enumeration. This only enlarges the candidate set. At equality the denominator parity forces all cost to have been used and the numerator of the normalised abundance forces the repeated row to have appeared (before that, the denominator after cancellation divides a squarefree product coprime to q). Check the self-return total e−3. Any remaining payment to 3 can be checked in the forced factorisation.

## Closing the list

The [replay](cube.log) of [cube.py](cube.py) gives the following list.

* With the pair, only 7³, 7⁴ and 11⁴ remain. [cube_pair.py](cube_pair.py) factors the forced successors, checks that the 3 payment is used and excludes those simple rows from the binary group. With three payments to q left, the binary forest test in Square exhausts [22 states](cube_pair.log).
* Without the pair, the list is 3³, 3⁴, 5⁴, 7³, 7⁴, 11⁴ and 13³. These are all covered by the earlier [sole core certificates](../research/erdos1052/erdos1052-terminal-prime-bounds.md#complete-classification-for-the-core-54). The two scripts erdos1052-small-sole-core.py and erdos1052-fifth-core.py were [rerun](cube_replay.log). Their only solution in the displayed cases is Wall's number at a=18. The [component check](component_check.log) verifies the unitary product and determinant three for that integer. The earlier 90 has repeated power 3² and is outside this list.

This leaves the single-entry chain, fork and two-entry component at determinant three.
