# A uniform exclusion for high-mantissa semiprime transfers with a small factor

No unitary perfect number has binary transfer $D=pq$ when
$$
p\in\{19,23,31,43,47,59\},\qquad
q\ge101\text{ is prime},\qquad q\equiv3\pmod4,\qquad
W=\frac{pq}{2^{\lfloor\log_2(pq)\rfloor}}\ge \frac{39}{20}.
$$
The argument bounds $a=v_2(n)$ uniformly by 166 and then excludes all remaining cases in the binary forest. It allows arbitrary residual width and terminal count. For each listed $p$, there are infinitely many eligible $q$: for all sufficiently large $j$, the interval $[(39/(20p))2^j,(2/p)2^j)$ contains primes congruent to 3 modulo 4 by the [prime number theorem in arithmetic progressions](https://academic.oup.com/qjmath/article/74/4/1505/7240642).

## Dyadic parts other than two

Write $a=km$ with $k$ a power of two and $m$ odd. Because both $p,q\equiv3\pmod4$, neither can divide the initial factor $2^k+1$ for $k\ge2$: every odd prime divisor of that factor has order $2k$ for base 2. At $k=4$ the initial seed 17 is simple, and $17+1=18$ supplies two copies of 3, contrary to $3\nmid D$.

For odd $a$, the initial factor 3 is a simple root. For $k\ge8$, the simple prime factors of $2^k+1$ have product 2 modulo 3, so at least one of them supplies the simple terminal 3. Its supplier $r$ satisfies $r\equiv1\pmod{2k}$ and $r\equiv1\pmod8$. Thus 2 is a quadratic residue modulo $r$, and its order $2k$ divides $(r-1)/2$. In particular $r\ge4k+1\ge33$.

Delete $r$ when present, isolating 3, and delete 3 itself. Also delete each simple row supplying $p$ or $q$ and its simple ancestors. Each repeated base has at most one supplier row in the binary forest because it occurs to exponent one in $D$. A row that supplies $p$ is at least $2p-1$, and its ancestry chain has abundance at most $p/(p-1)$ by the [charged-path telescope](erdos1052-prime-transfer-spectrum.md#removing-charged-paths). The same statement holds for $q$. Overlaps can only decrease the total deletion loss. No retained successor loses a simple child, and the retained forest is pure and omits 3. The [pure no-3 cap](erdos1052-pure-prime-square.md#every-noninitial-layer-at-k1-spends-transfer) bounds its abundance by $1319/1000$. Therefore the original simple binary abundance satisfies
$$
\frac W{1+2^{-a}}
<
\frac43\frac{34}{33}\frac{19}{18}\frac{101}{100}\frac{1319}{1000}
<
\frac{39/20}{1+2^{-14}} .
$$
The factor $34/33$ may be omitted for odd $a$. The inequality excludes $a\ge14$ in both phases.

## Dyadic part two and a small transfer factor

At $k=2$, the [pointwise semiprime shape theorem](erdos1052-semiprime-shapes.md#pointwise-shapes-when-omegad2), including its [exclusion of composite indices other than the listed exception](erdos1052-semiprime-shapes.md#excluding-ell2-and-3ell-at-k2), gives $m=1$, an odd prime $\ell$, or $9$. The initial component $5\to3$ is pure, and both of these simple bases are absent from every noninitial layer.

For $\ell\ge7$, both signed halves of the $\ell$-layer [spend transfer](erdos1052-signed-layer-transfer-lower-bound.md#every-prime-index-layer-at-least-seven-spends-both-units). Since $\Omega(D)=2$, one half spends exactly $p$ and the other exactly $q$. Set $X=2^{(\ell-1)/2}$. The half spending $p$ has seed factor
$$
G=\frac{2^\ell(1+\sigma/X+1/(2X^2))}{u},\qquad u\in\{1,5\},\quad \sigma\in\{+1,-1\}.
$$
Its simple abundance is $2^C p/G$ for an integer $C$, and is in $[1,2)$. Put $V=up/2^{\lfloor\log_2(up)\rfloor}$. For $\ell\ge85$, the number $V/(1+\sigma/X+1/(2X^2))$ differs from $V$ by less than $3/X<2^{-40}$. Also $V$ is at distance at least $1/256$ from either endpoint of $[1,2]$ for all primes $7\le p\le61$. Thus this value lies in $[1,2)$ and is the unique dyadic normalization of $p/G$. The exact gaps below exclude both choices of $u$ for every prime $7\le p\le61$. The search allows at most one copy of $p$ from the simple forest. Direct seed input at $p$ merely leaves this budget unspent. It never allows simple 3, 5 or $p$.

Run from the research directory. Each expected pair records the number of visited states and greatest search horizon. The underlying [uncapped one-return verifier](erdos1052-semiprime-three-intervals.py) permits arbitrary forest width and depth.

~~~python
from fractions import Fraction
from runpy import run_path

pure = run_path("erdos1052-pure-forest-gap.py")
gap = run_path("erdos1052-semiprime-three-intervals.py")["verify_gap"]
expected = {
    7: ((2, 27), (12, 2166)),
    11: ((34, 798), (8, 58)),
    13: ((3, 52), (4, 2166)),
    17: ((41, 53248), (138, 193752)),
    19: ((445, 718791295502), (31, 205)),
    23: ((13, 187), (5, 48)),
    29: ((5, 47), (5, 211)),
    31: ((3, 33), (8, 486)),
    37: ((14, 3975), (23, 205)),
    41: ((938, 39404707182), (6, 73)),
    43: ((20, 798), (5, 58)),
    47: ((10, 125), (5, 46)),
    53: ((6, 64), (17, 12682)),
    59: ((5, 46), (85, 13501428)),
    61: ((4, 42), (328, 3577322)),
}
radius = Fraction(1, 2**40)
for p, counts in expected.items():
    omitted = {3, 5, p}

    def vertices(roots, cutoff, horizon):
        for prime, children in pure["next_vertices"](roots, cutoff, horizon):
            if prime not in omitted:
                yield prime, children

    def prime_candidate(prime):
        return prime not in omitted and pure["could_be_prime"](prime)

    for transfer, result in zip((p, 5*p), counts, strict=True):
        center = Fraction(transfer, 1 << (transfer.bit_length()-1))
        assert gap(
            center-radius, center+radius, vertices, prime_candidate,
            base=p, budget=1, omit_three=True,
        ) == result
~~~

Thus $a\le166$. More precisely the remaining exponents are $1,3,5,7,9,11,13,8,2,18$ and $2\ell$ for odd primes $\ell\le83$.

## Exact binary closure at the remaining exponents

For each remaining exponent and each listed $p$, traverse every odd successor factor other than $p$, ignoring excess copies and stopping repeated visits to a base. All simple successor edges strictly decrease the prime, so this traversal is finite. A valid $q$ must appear in this relaxed traversal: a supplier of $q$ is either the binary seed or a simple row reached from the seed along a path that stops at neither repeated base. Test the exact binary forest for each candidate $q$ satisfying the congruence and mantissa restrictions, this time stopping at both bases. An ordinary simple prime can be received only once, and the repeated output at $p,q$ must be exactly one copy each. The replay checks every factorization by multiplication and certifies its prime factors.

~~~gp
cache = Map();
checked_factor(n) = {
    my(f);
    if(mapisdefined(cache,n,&f), return(f));
    f=factorint(n);
    if(factorback(f)!=n,error("bad factorisation"));
    for(i=1,matsize(f)[1],if(!isprime(f[i,1]),error("bad prime")));
    mapput(cache,n,f);
    f;
};

candidate_bases(parts,p) = {
    my(todo=List(parts), seen=Map(), candidates=List(), f, r);
    while(#todo,
        f=checked_factor(todo[#todo]); listpop(todo);
        for(i=1,matsize(f)[1],
            r=f[i,1];
            if(r<=2 || r==p || mapisdefined(seen,r),next());
            mapput(seen,r,1); listput(todo,r+1);
            if(r>=101 && r%4==3,listput(candidates,r));
        )
    );
    Vec(candidates);
};

binary_ok(parts,p,q) = {
    my(todo=List(parts),seen=Map(),input_p=1,input_q=1,f,r,v);
    while(#todo,
        f=checked_factor(todo[#todo]); listpop(todo);
        for(i=1,matsize(f)[1],
            r=f[i,1];v=f[i,2];
            if(r==2,next());
            if(r==p,input_p-=v;if(input_p<0,return(0));next());
            if(r==q,input_q-=v;if(input_q<0,return(0));next());
            if(v!=1 || mapisdefined(seen,r),return(0));
            mapput(seen,r,1);listput(todo,r+1);
        )
    );
    input_p==0 && input_q==0;
};

{
    my(exponents=List([1,3,5,7,9,11,13,2,8,18]), p, q, m, a, parts,
       qlist, tests=0, least_bases=[19,23,31,43,47,59]);
    forprime(l=3,83,listput(exponents,2*l));
    exponents=Set(Vec(exponents));
    if(#exponents!=32,error("exponent count"));
    for(j=1,#exponents,
        a=exponents[j];m=a/2;
        parts=if(a%4==2,[2^m+2^((m+1)/2)+1,2^m-2^((m+1)/2)+1],[2^a+1]);
        if(vecprod(parts)!=2^a+1,error("seed product"));
        for(i=1,#least_bases,
            p=least_bases[i];
            qlist=candidate_bases(parts,p);
            for(k=1,#qlist,
                q=qlist[k];
                if(20*p*q<39*2^logint(p*q,2),next());
                tests++;
                if(binary_ok(parts,p,q),error("surviving closure",[a,p,q]));
            )
        )
    );
    if(tests!=19,error("candidate count"));
    print("19 candidates in 32 exponents, no surviving binary closure");
}
~~~
