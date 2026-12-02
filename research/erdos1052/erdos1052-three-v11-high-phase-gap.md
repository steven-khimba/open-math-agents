# Three dyadic phase restrictions for the sole repeated component $3^{11}$

Let $a=v_2(n)=km$ for a unitary perfect number whose sole repeated odd component is $3^{11}$, with $k$ a power of two and $m$ odd. If $k\ge64$, then $m=1$. The phase $k=2$ is impossible. At $k=1$, the exponent $a=m$ is a prime at least $179$. These restrictions allow arbitrarily many simple roots and descendants. The full component remains open.

## High phases

The [prime-index restriction](erdos1052-three-v11-prime-index.md#the-phases-kge64) gives $m=1$ or $m$ prime. In the prime case the simple binary forest divides into two descendant-closed layers with disjoint prime sets. Each sends four copies of $3$, and each has abundance $A=2^h3^4e^{-R}$ for some integer $h$ and $|R|<2^{-63}$. The core gives $1\le A<3^8/2^{12}$. Of the powers of two multiplying $3^4e^{-R}$, only $h=-6$ falls in this interval. In particular

$$
\left|A-\frac{81}{64}\right|<2^{-60}.
$$

Both layers omit all the core primes $E=\{3,7,17,67,83,331,661\}$. Disjointness guarantees that one layer omits $5$. The exact gap search below excludes the displayed interval for a simple forest with at most four copies of transfer to $3$ that omits $E\cup\{5\}$. Thus $m$ cannot be prime. A second check omitting $11$ in place of $5$ independently suffices for the same argument.

For the remaining $a=2^t$, the earlier [Fermat obstructions](erdos1052-three-v11-prime-index.md#the-phases-kge64) and four extra path certificates below exclude every $6\le t\le19$. Thus this branch starts at $a\ge2^{20}$. The extra certificates use listed seed factors from the [Fermat Search catalogue](https://www.fermatsearch.org/factors/faclist.php), verifying the factor congruences directly. At stages $8,14$ a seed path supplies $7$, already supplied by $83$ in the core. At stages $9,16$ a seed path reaches a simple prime whose successor contains a square of another simple prime.

## Dyadic part two

Suppose $a=2m$. The initial seed factor $5$ supplies one copy of $3$, so the other layers have at most seven copies available. Let a prime $\ell\ge89$ divide $m$. In the prime-index layer the two signed odd factors are $2^\ell\pm2^{(\ell+1)/2}+1$, with the factor divisible by $5$ divided by $5$. The raw factor and the divided factor occupy disjoint descendant forests. Both omit $E$ and $5$, and both [spend positive transfer](erdos1052-signed-layer-transfer-lower-bound.md#every-prime-index-layer-at-least-seven-spends-both-units).

The exact abundance of a half sending $J$ copies is a power of two times $3^J$ divided by the half's seed factor. Normalising that factor by $2^\ell$ places the abundance within $2^{-40}$ of the dyadic mantissa of $3^J$ for the raw half, or of $5\cdot3^J$ for the divided half. Indeed the relative correction is smaller than $2^{-43}$ for $\ell\ge89$. For $J=1,2,3$ these mantissas are respectively $3/2,9/8,27/16$ in the raw half and $15/8,45/32,135/128$ in the divided half. The global upper bound $W=3^8/2^{12}$ excludes $27/16$ and $15/8$ with the corrections. The four gap checks below exclude the other cases. Thus each half needs at least four copies, above their combined budget of seven. Every odd prime below $89$ is excluded by the exact closure check below, which starts with the seed divisor $2^{2\ell}+1$. This forces $m=1$, but $a=2$ fails the core dyadic cost of $13$.

## Odd exponents

Suppose $a$ is odd. The binary transfer includes the seed valuation $v_3(2^a+1)=1+v_3(a)$, counted separately from the transfer of the simple rows. Even including those direct copies, there are eight copies in total. Every noninitial layer [spends transfer](erdos1052-pure-prime-square.md#every-noninitial-layer-at-k1-spends-transfer). For a prime divisor $\ell\ge179$ of $a$, the normalised seed $\Phi_{2\ell}(2)/2^{\ell-1}$ is $(2/3)(1+2^{-\ell})$. Consequently the layer sending $J$ copies has abundance close to the dyadic mantissa of $3^{J+1}$. If $J=1$ the centre is $9/8$, and if $J=3$ it is $81/64$. The indicated corrections are less than $2^{-52}$, so the exact gap checks below exclude both cases. The centres for $J=2,4$ are $27/16,243/128$, both above $W$ even with the correction. Thus the prime-index layer sends at least five copies. Distinct such layers cannot coexist. If $\ell^2\mid a$, its second layer has normalised seed $(1+2^{-\ell^2})/(1+2^{-\ell})$, so its centres are the dyadic mantissas of $3^J$. The gaps at $3/2$ and $9/8$ and the upper bound at $27/16$ force at least four further copies, again impossible.

For all primes from $17$ through $173$, and for each odd index in

$$
15,21,25,27,33,35,39,49,55,65,77,91,121,143,169,
$$

the closure check below contradicts $2^d+1\mid2^a+1$. The only possible part of $a$ supported on primes below $179$ is therefore $1,3,5,7,9,11$ or $13$. These numbers also fail as the entire exponent by comparing their forced dyadic costs to $a+1$. If there is a large prime divisor, the possibilities $9,11,13$ for the small part force four existing copies outside the core, including direct factors of $3$. They cannot coexist with the five from the large prime's layer.

For $a=d\ell$ with $d=3,5,7$ and $\ell\ge179$ prime, the mixed layer has normalised seed within a multiplicative factor $1+O(2^{-\ell})$ of $(3/2)/(1+2^{-d})$. More explicitly, its ratio to this quantity is $(1+2^{-d\ell})/(1+2^{-\ell})$. At $J=1$ the abundance would be within $2^{-32}$ of $9/8,33/32,129/128$ for $d=3,5,7$, respectively. These three exact gaps force at least two mixed-layer copies. The factors already supply at least two copies outside the large and mixed layers: for $d=3$ they come directly from the seed, and for $d=5,7$ they come from the direct seed valuation and the forced prime $11$. The resulting minimum of $2+5+2=9$ exceeds the budget. The odd exponent must therefore itself be prime and at least $179$.

## Exact replay

The existing [bounded-return verifier](erdos1052-semiprime-three-intervals.py) builds simple forests in increasing order and bounds the abundance of all unseen rows by the ancestry-chain tail. Its primality filter admits potential pseudoprimes, a conservative relaxation. No bound on root count, depth, width or terminal count is assumed.

~~~sh
python3 - <<'PY'
from fractions import Fraction
from runpy import run_path

pure = run_path('erdos1052-pure-forest-gap.py')
verify = run_path('erdos1052-semiprime-three-intervals.py')['verify_gap']
core = {3, 7, 17, 67, 83, 331, 661}

def gap(centre, budget, omitted, bits):
    radius = Fraction(1, 1 << bits)
    def uncharged(roots, cutoff, horizon):
        return (row for row in pure['next_vertices'](roots, cutoff, horizon)
                if row[0] not in omitted)

    def charged_candidate(p):
        return p not in omitted and pure['could_be_prime'](p)

    return verify(centre - radius, centre + radius, uncharged,
                  charged_candidate, budget=budget, omit_three=True)

cases = (
    (81, 64, 4, {5}, 60, (110145, 130566262633872477)),
    (81, 64, 4, {11}, 60, (217319, 191446635658500870)),
    (3, 2, 1, {5}, 32, (7, 52)),
    (9, 8, 2, {5}, 32, (227, 21008297)),
    (45, 32, 2, {5}, 32, (26, 107)),
    (135, 128, 3, {5}, 40, (7454, 2962697122637)),
    (81, 64, 3, set(), 52, (23973, 794672805505749)),
    (3, 2, 1, set(), 32, (22, 192)),
    (9, 8, 2, set(), 32, (227, 21008297)),
    (9, 8, 1, set(), 32, (28, 1291)),
    (33, 32, 1, set(), 32, (14, 71869)),
    (129, 128, 1, set(), 32, (4, 3911)),
)
for num, den, budget, omit, bits, expected in cases:
    result = gap(Fraction(num, den), budget, core | omit, bits)
    assert result == expected
    print(num, den, budget, *result)
PY
~~~

The next replay checks the finitely many partial seed closures. Each listed factorisation is checked by reconstruction and certified primality. The closure includes the entire repeated core but only the displayed seed divisor. A second occurrence of any simple prime, or more than eleven supplied copies of $3$, is already a contradiction for the full seed. The returned live-state data are the number of copies of $3$ supplied and the summed powers of two in the successors.

~~~gp
closure(seed) = {
    my(todo=List([3^11+1,seed]), seen=Set(), t, f, p, copies=0, twos=0);
    while(#todo,
        t=todo[#todo]; listpop(todo);
        f=factorint(t);
        if(factorback(f)!=t,error("factorisation reconstruction"));
        for(i=1,matsize(f)[1],
            p=f[i,1]; if(!isprime(p),error("prime certificate"));
            if(p==2,twos+=f[i,2];next);
            if(p==3,copies+=f[i,2];if(copies>11,return(0));next);
            if(f[i,2]>1 || setsearch(seen,p),return(0));
            seen=setunion(seen,[p]);listput(todo,p+1);
        );
    );
    [copies,twos]
};
{
    my(first=0, second=0, exponents=[1,3,5,7,9,11,13],
       expected=[[4,13],[5,13],[5,15],[5,17],[7,16],[7,18],[7,20]],
       composite=[15,21,25,27,33,35,39,49,55,65,77,91,121,143,169]);
    forprime(p=3,83,
        if(closure(2^(2*p)+1)!=0,error("even phase survived")); first++);
    forprime(p=17,173,
        if(closure(2^p+1)!=0,error("odd prime divisor survived")); second++);
    for(i=1,#composite,
        if(closure(2^composite[i]+1)!=0,error("odd composite divisor survived")));
    for(i=1,#exponents,
        if(closure(2^exponents[i]+1)!=expected[i] || expected[i][2]<=exponents[i]+1,
           error("small odd exponent survived")));
    if(first!=22 || second!=34,error("prime counts"));
    print(first," even-half indices, ",second," odd prime divisors, ",#composite," odd composite divisors");
}
{
    my(paths=[
        [8,[1238926361552897,206487726925483,4442124751,17209,1721],7,1],
        [9,[741640062627530801524787141901937474059940781097519023905821316144415759504705008092818711693940737,
             496412357849752879199991393508659621191392758432074313189974107191710682399400942498539967666627],89,2],
        [14,[116928085873074369829035993834596371340386703423373313,
              78068824171447136188657471,68244480929,72421],7,1],
        [16,[188981757975021318420037633,240517,499],5,2]
    ], stage,path,last,valuation);
    if((83+1)%7,error("core supply at 7"));
    for(i=1,#paths,
        [stage,path,last,valuation]=paths[i];
        if(Mod(2,path[1])^(2^stage)!=-1,error("Fermat seed divisibility"));
        if(!isprime(last) || last==3 || valuation==1 && last!=7,error("collision target"));
        for(j=1,#path,if(!isprime(path[j]) || path[j]==3,error("path primality")));
        for(j=1,#path-1,if((path[j]+1)%path[j+1],error("path divisibility")));
        if((path[#path]+1)%last^valuation,error("collision divisibility"));
    );
    print(#paths," further Fermat stages excluded");
}
~~~
