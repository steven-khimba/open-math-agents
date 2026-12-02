# Small supplied primes in the remaining sole-$3^{11}$ phases

Let $a=v_2(n)$ for a unitary perfect number whose sole repeated odd component is $3^{11}$. The [phase exclusions](erdos1052-three-v11-high-phase-gap.md), the [phase-eight certificate](erdos1052-three-v11-phase-eight-native.md) and the [seed screen](erdos1052-three-v11-odd-prime-screen.md) leave $a$ an odd prime at least $1259$ or a power of two at least $2^{20}$. In either case the simple rows include $5,11$ and at least one of $19,23,31$. The unique supplier of $5$ belongs to $\{19,29,59,79\}$, and the supplier of $11$ is a different row. In addition, the odd exponent $1459$, one of the three survivors below $1500$ in the earlier screen, is impossible.

## The forced rows and their suppliers

The core $3^{11}$ and its forced branches $67\to17$ and $661\to331\to83\to7$ contribute abundance $2^{13}/3^8$. The remaining simple rows omit $E=\{3,7,17,67,83,331,661\}$, and their forest has abundance

$$
A=\frac{W}{1+2^{-a}},\qquad W=\frac{6561}{4096}.
$$

Their total simple transfer is at most eight copies of $3$. Thus $W-A<2^{1-a}$, inside each tested gap below. Omitting $5$ or $11$ rules out its absence. Omitting $19,29,59,79$ forces one of them to occur, and each supplies $5$. Keeping only rows whose successors are divisible by both $5$ and $11$ or by neither excludes the possibility of a common supplier. Omitting $19,23,31$ excludes the absence of all three.

Neither $5$ nor $11$ can be a seed root in these phases, because the orders of $2$ at them are $4$ and $10$. In both phases every simple seed prime $q$ has order $2a$ for $2$, so $q\equiv1\pmod{2a}$. In the power-of-two phase this congruence also gives $q\equiv1\pmod8$, so $2$ is a quadratic residue and $q\equiv1\pmod{4a}$. In particular the supplier of $5$ is smaller than every seed root and itself needs a distinct simple supplier.

## Two certificates at $a=1459$

Write $r=3538966647017366178930789720372963502043$, a verified prime factor of $2^{1459}+1$ taken from the [Cunningham main tables](https://homes.cerias.purdue.edu/~ssw/cun/pmain1126a.txt). One of its successors' paths is

$$
r\ \longrightarrow\ 707111409723366565087\ \longrightarrow\ 22097231553855205159.
$$

The last prime supplies $5$ directly and also supplies $60007169$, which supplies $5$ again. All path members are distinct simple primes, so both supplies are impossible together.

Independently, let $q=(2^{1459}+1)/(3r)$. The replay checks that $q$ is prime and that $q+1$ supplies $11$. The successors of $r,q,11$ each supply one copy of $3$, and the seed supplies one directly. Since the core already spends three copies, the residual charge budget is four. The three deleted simple rows $r,q,11$ are closed upwards along their supplier paths, so the remaining forest is closed under simple children. Its abundance is

$$
\frac{W_1}{(1+2^{-1459})(1+1/r)(1+1/q)},\qquad
W_1=\frac{24057}{16384}.
$$

This falls in $[W_1-2^{-52},W_1)$, where the residual omission test below excludes all such forests. Removing the two large seed roots does not require factoring their successors completely.

## Exact replay

Run the gap tests from the research directory. Each test admits any number of simple rows and allows extra candidates through necessary primality filters.

~~~sh
python3 - <<'PY'
from fractions import Fraction
from runpy import run_path

pure = run_path('erdos1052-pure-forest-gap.py')
verify = run_path('erdos1052-semiprime-three-intervals.py')['verify_gap']
core = {3, 7, 17, 67, 83, 331, 661}
whole = Fraction(6561, 4096)
tests = (
    (whole, 8, 24, {5}, False, (136, 118)),
    (whole, 8, 24, {11}, False, (2540, 826)),
    (whole, 8, 8, {19, 29, 59, 79}, False, (8192, 1390)),
    (whole, 8, 8, set(), True, (1185, 641)),
    (whole, 8, 8, {19, 23, 31}, False, (393, 246)),
    (Fraction(24057, 16384), 4, 52, {11}, False, (182414, 15058280624301630)),
)
for centre, charge, bits, unavailable, same, expected in tests:
    omitted = core | unavailable

    def allowed(p):
        return p not in omitted and (not same or bool((p + 1) % 5) == bool((p + 1) % 11))

    def uncharged(roots, cutoff, horizon):
        return (row for row in pure['next_vertices'](roots, cutoff, horizon) if allowed(row[0]))

    def charged_candidate(p):
        return allowed(p) and pure['could_be_prime'](p)

    answer = verify(centre - Fraction(1, 1 << bits), centre, uncharged, charged_candidate,
                    budget=charge, omit_three=True)
    assert answer == expected
    print(bits, *answer)

r = 3538966647017366178930789720372963502043
q = (2**1459 + 1) // (3 * r)
assert 3 * r * q == 2**1459 + 1
assert Fraction(24057, 16384) * (Fraction(1, 2**1459) + Fraction(1, r) + Fraction(1, q)) < Fraction(1, 2**52)
PY

gp -q -s 96000000 <<'GP'
{
    my(r=3538966647017366178930789720372963502043,
       q=(2^1459+1)/(3*r), u=707111409723366565087,
       v=22097231553855205159, w=60007169);
    if(Mod(2,r)^1459!=-1 || denominator(q)!=1,error("seed divisibility"));
    for(i=1,5,if(!isprime([r,q,u,v,w][i]),error("prime certificate")));
    if((r+1)%u || (u+1)%v || (v+1)%w || (v+1)%5 || (w+1)%5,error("collision paths"));
    if((q+1)%11 || valuation(r+1,3)!=1 || valuation(q+1,3)!=1,error("fixed containment"));
    print("a=1459: certified seed roots and both paths to 5");
}
GP
~~~
