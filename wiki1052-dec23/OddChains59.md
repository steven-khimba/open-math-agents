# Congruence restrictions on odd-exponent descent chains

Let `n` be unitary perfect.  Suppose first that every odd prime base in
`n` has odd exponent.  For an odd prime `p | n`, define `T(p)` to be the
largest odd prime factor of `p+1`, when one exists.

Since the exponent of `p` is odd, `p+1` divides the successor of its full
power.  It follows that `T(p)` also divides `n`.  Moreover `T(p)<p`.
Iteration therefore gives a strictly decreasing chain

    p_0 > p_1 > ... > p_r,        p_{i+1}=T(p_i),
    p_i+1=d_i p_{i+1},            d_i even.                     (1)

It ends at a Mersenne prime `p_r=2^s-1`.  Only oddness of the exponents
on the displayed vertices is needed for this conclusion.

This note gives a deterministic congruence condition on every such chain.
It is a new restriction within these notes.  It complements the statistical
chain sieve in [ChainCount58](ChainCount58.md) and the thin-target estimates
for reverse paths in [AbundanceJumps2](AbundanceJumps2.md).

## The affine collision lemma

For `0<=i<j<=r`, put

    D_(i,j)=d_i d_(i+1)...d_(j-1),
    C_(i,j)=1+d_i+d_i d_(i+1)+...+d_i...d_(j-2).

Repeated substitution in (1) gives

    p_i = D_(i,j) p_j - C_(i,j).                                (2)

Fix an odd prime `ell<p_r` which divides none of the `d_i`.  Write every
`p_i` as an affine function of the endpoint `t=p_r`.  Each function has
one root modulo `ell`.  The actual residue of `t` avoids all of these
roots, since every `p_i` is a prime larger than `ell`.

The roots belonging to positions `i<j` coincide precisely when

    C_(i,j) == 0 mod ell.                                       (3)

Indeed (2) shows that a common zero forces (3), and the converse follows
because all the multipliers are invertible modulo `ell`.  Hence the number
of distinct roots is at most `ell-1`.  In particular, if a segment has at
least `ell` vertices, then either

    ell divides some d_i,

or `ell` divides one of the intervening integers `C_(i,j)`.

This restriction depends only on the edge multipliers.  It can be checked
before the exponents or the other successor factors are known.  For
example, three consecutive chain primes above three satisfy

    3 | d_i d_(i+1),    or    d_i == 2 mod 3.                    (4)

To prove (4), assume both multipliers are nonzero modulo three.  The roots
at adjacent positions cannot coincide.  Three roots must therefore make
the first and third coincide, which says `1+d_i == 0 mod 3`.

## A complete restriction for multiplier two

Suppose a final run has `d_i=2` on `r` consecutive edges.  Number the run
so that its endpoint is `p_r`.  Then

    p_i = 2^(r-i)(p_r-1)+1.                                    (5)

For an odd prime `ell<p_r`, the collision condition becomes

    ord_ell(2) | j-i.                                           (6)

Thus the forbidden endpoint residues are

    p_r == 1-2^(-k) mod ell,       0<=k<=r.                     (7)

This is an exact finite sieve, rather than a density estimate.

There is a particularly clean consequence when two is a primitive root
modulo `ell`.  If `r>=ell-2`, the powers in (7) run through every nonzero
residue.  All residues except one are forbidden, giving

    p_r == 1 mod ell.                                           (8)

Let `G_r(p_r)` be the set of odd primes `ell<p_r` such that two is a
primitive root modulo `ell` and `ell<=r+2`.  Equations (5)--(8) prove

    product_(ell in G_r(p_r)) ell  |  p_r-1.                    (9)

If the run terminates at the Mersenne prime `p_r=2^s-1`, they also prove

    lcm_(ell in G_r(p_r)) (ell-1)  |  s-1.                      (10)

No form of Artin's conjecture is used.  Any explicit finite list of primes
for which two is a primitive root gives a certified restriction.

For illustration, the following values use only direct order calculations.
The column headed `Q_r` is the product in (9), assuming `p_r>r+2`, and
`L_r` is the least common multiple in (10).

| run length `r` | primitive-root primes through `r+2` | `Q_r` | `L_r` |
|---:|---|---:|---:|
| 3 | 3, 5 | 15 | 4 |
| 9 | 3, 5, 11 | 165 | 20 |
| 17 | 3, 5, 11, 13, 19 | 40,755 | 180 |
| 27 | previous and 29 | 1,181,895 | 1,260 |
| 51 | previous and 37, 53 | 2,317,696,095 | 16,380 |
| 57 | previous and 59 | 136,744,069,605 | 475,020 |
| 67 | previous and 61, 67 | 558,873,012,475,635 | 5,225,220 |

For these displayed run lengths the condition `p_r>r+2` causes no small
endpoint exception once `r>=3`.  The Mersenne endpoints below 59 are
`3,7,31`, and their multiplier-two chains fail before length two.

## Interaction with the binary budget

When every odd exponent is odd, lifting at two gives the exact identity

    a+1 = sum_(p odd, p|n) v_2(p+1),       a=v_2(n).             (11)

Along (1), each nonterminal contribution is `v_2(d_i)`.  A terminal
Mersenne prime `2^s-1` contributes `s`.  Therefore every final
multiplier-two run satisfies

    r+s <= a+1.                                                 (12)

Combining (10) and (12), a run of length `r` forces

    a >= r + L_r                                                (13)

whenever the primes defining `L_r` are below the endpoint.  For example,
a run of length 57 forces `s == 1 mod 475020` and hence
`a>=475077`.  It also forces the endpoint itself to exceed
`136,744,069,605` by (9).

## Use and limitation

The affine collision lemma can be inserted into a chain search without
factoring any full successor.  Every small prime either divides a
multiplier, divides a short `C_(i,j)`, or removes a residue class for the
endpoint.  The multiplier-two case gives a strong deterministic condition
on both the terminal Mersenne prime and its index.

This does not settle the all-odd-exponent case.  Arbitrary even multipliers
can absorb the small primes or create the collisions in (3), and different
`T`-chains can merge at a common descendant.  The result nevertheless
rules out long cheap terminal runs unless the binary exponent and endpoint
simultaneously satisfy rapidly growing congruence conditions.

## Two terminal steps below the first 49 ranks

A separate finite restriction is much stronger for short runs.
Use the [GIMPS table](https://www.mersenne.org/primes/) through
its confirmed rank 51. A terminal run of at least two consecutive
multipliers 2 requires both

    2^(s+1)−3,    2^(s+2)−7

to be prime. Below s=74,207,281 this is impossible, so even
two such terminal edges require a≥74,207,282 under (11). The
same argument uses only odd exponents on the three vertices.

Indeed [terminal59.py](terminal59.py) exhibits [small proper
divisors](terminal59.log) for at least one of the two numbers at
each of ranks 1–51 except s=132,049 and s=74,207,281. At the
former put x=2^132050−3. [PARI/GP](terminal59.gp) computes the
least nonnegative residue of 2^(x−1) modulo x. Reduced further
modulo 1,000,000,007 the [result](terminal59-gp.log) is 320,994,261,
so x is composite by Fermat's little theorem. At s=74,207,281
the two-step test is unresolved. A run of five steps there is
excluded by 139 dividing 2^(s+5)−63. Hence five terminal steps
would require s>82,589,933. This uses completeness only through
rank 51 and makes no assumption on provisional ranks.
