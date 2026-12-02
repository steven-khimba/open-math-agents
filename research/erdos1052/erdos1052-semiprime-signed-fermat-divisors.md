# Extending the semiprime exclusion to Fermat divisors and larger factors

Write $W(D)=D/2^{\lfloor\log_2 D\rfloor}$ and call a prime a Fermat divisor if it divides some $2^{2^s}+1$. The [small-factor semiprime exclusion](erdos1052-semiprime-signed-uniform-bound.md) extends to the following families at arbitrary residual width.

1. Let $p\in\{11,13,19,23,29,31,37,41,43,47,53,59,61\}$ and let $q\ge101$ be prime with either $q\equiv1\pmod3$ or $q$ not a Fermat divisor. For $D=pq$ and $W(D)\ge39/20$, the only possible binary closure is at $D=4033$, $a=18$. Its residual completion is the [existing 4033 case](erdos1052-residual-4033.md).
2. Let $p\in\{17,257,641,65537,274177,6700417,67280421310721\}$ and let $q>p$ be prime with $q\ge10001$. If $p<65537$, require either $q\equiv1\pmod3$ or $q$ not a Fermat divisor. For $D=pq$ and $18593/10000\le W(D)<1860/1000$, no binary closure exists.
3. Let both factors of $D=pq$ be primes at least $10001$, allowing $p=q$. No binary closure exists for $18593/10000\le W(D)<1860/1000$, without a congruence condition on either factor.

Each family is infinite. For any listed $p$ in the first two families, or any fixed prime $p\ge10001$ in the third, there are infinitely many primes $q\equiv3\pmod4$ in the prescribed mantissa window by the [prime number theorem in arithmetic progressions](https://academic.oup.com/qjmath/article/74/4/1505/7240642). Such $q$ are non-Fermat.

## Isolating 3 when the initial seed contains it or supplies it

Write $a=km$ for $k$ a power of two and $m$ odd. At odd $a$, simple 3 is an isolated seed root. At even $a$, the initial factor $2^k+1$ has residue 2 modulo 3. If all of its repeated prime factors are $1\pmod3$, their removal leaves a product of simple primes with residue 2, so some simple initial root $r$ supplies 3. This copy is unique because $3\nmid D$. For $k\ge8$, the order of 2 modulo $r$ is $2k$, and $r\equiv1\pmod8$, so quadratic reciprocity gives $r\ge4k+1$.

Delete $r$ when present, then delete 3, along with every simple supplier of $p,q$ and its simple ancestry. The [charged-path telescope](erdos1052-prime-transfer-spectrum.md#removing-charged-paths) bounds the loss of a supplier path beginning at $s$ by $(s+1)/(s-1)$. The generic lower bound $s\ge2p-1$ gives loss at most $p/(p-1)$. For recipients $11,13,17$, respectively, the possible smaller supplier values $21$, $25,51,77$, and $33$ are composite. Thus their supplier minima are at least $43,103,67$, and the losses are at most $22/21,52/51,34/33$ respectively. The retained forest is pure and omits 3, so its abundance is below $1319/1000$ by the [pure no-3 cap](erdos1052-pure-prime-square.md#every-noninitial-layer-at-k1-spends-transfer).

For family 1, each listed $p$ has order for base 2 that is not a power of two. This follows by checking $2^{2^{v_2(p-1)}}\not\equiv1\pmod p$. Thus any repeated factor of the initial seed is $q$ and must be $1\pmod3$. The phase $k=4$ is impossible because the simple initial 17 supplies two copies of 3. In the odd phase and all $k\ge8$, the simple binary abundance is bounded by
$$
\frac W{1+2^{-a}}
<
\frac43\frac{34}{33}\frac{19}{18}\frac{101}{100}\frac{1319}{1000}
<
\frac{39/20}{1+2^{-14}} .
$$
The factor $34/33$ is needed only in the even phase. This excludes $a\ge14$ outside $k=2$.

## Direct Fermat charges in family 2

The exponents $k$ for which the displayed $p$ can divide $2^k+1$ are verified by $2^k\equiv-1\pmod p$ for $k=4,8,32,16,64,32,64$ in the displayed order. If either transfer prime is an initial seed factor, its entire copy is already spent. Delete the paths supplying the other prime to obtain a pure forest. When $p$ is the direct factor, loss is at most $10001/10000$. When $q$ is a direct factor with $q\equiv2\pmod3$, family 2 requires $p\ge65537$, so loss is at most $65537/65536$. By the [pure gap at $[1859/1000,1860/1000)$](erdos1052-prime-transfer-intervals.py), both cases are impossible for $a\ge14$, since the original simple binary abundance is $W/(1+2^{-a})$ and
$$
\frac{18593/10000}{1+2^{-14}}\frac{10000}{10001}>\frac{1859}{1000},
\qquad
\frac{18593/10000}{1+2^{-14}}\frac{65536}{65537}>\frac{1859}{1000}.
$$

In the other even phases outside $k=2$, the initial seed either has no repeated factors or has only a direct $q\equiv1\pmod3$. The simple initial 17 excludes $k=4$ in this situation. For $p=17$ and $k=8$, the simple chain $257\to43\to11$ forces two copies of 3, since $257+1=2\cdot3\cdot43$ and $11+1=4\cdot3$. Otherwise isolate simple 3, starting with its initial supplier if there is one. For $p=17$ this supplier occurs only at $k\ge16$, so its loss is at most $66/65$. For $p\ge257$ use $34/33$. Both give the contradiction for $a\ge14$ by the exact inequalities
$$
\frac43\frac{66}{65}\frac{34}{33}\frac{10001}{10000}\frac{1319}{1000}
<
\frac{18593/10000}{1+2^{-14}},
\qquad
\frac43\frac{34}{33}\frac{257}{256}\frac{10001}{10000}\frac{1319}{1000}
<
\frac{18593/10000}{1+2^{-14}} .
$$
For odd $a$ the same bounds apply with 3 already isolated.

## Dyadic part two

Use the [pointwise semiprime shapes](erdos1052-semiprime-shapes.md) and their [composite-index check](erdos1052-semiprime-shapes.md#excluding-ell2-and-3ell-at-k2). At $a=2m$ the possibilities are $m=1$, an odd prime $\ell$, or $9$. The initial component $5\to3$ is pure. When $\ell\ge7$, [each signed half spends a unit](erdos1052-signed-layer-transfer-lower-bound.md#every-prime-index-layer-at-least-seven-spends-both-units), so one half spends exactly the listed $p$. Its abundance is within $3/2^{(\ell-1)/2}$ of either $W(p)$ or $W(5p)$ for $\ell\ge85$, by the [signed normalization calculation](erdos1052-semiprime-signed-uniform-bound.md#dyadic-part-two-and-a-small-transfer-factor). Every listed centre for either family is farther than $2^{-40}$ from 1 and 2, ensuring that the normalized value is the unique one in $[1,2)$. The original 30 gaps cover family 1. For family 2 the extra gaps and the direct-phase pure gap replay as follows.

~~~python
from fractions import Fraction
from runpy import run_path

pure = run_path("erdos1052-pure-forest-gap.py")
gap = run_path("erdos1052-semiprime-three-intervals.py")["verify_gap"]
pure_gap = run_path("erdos1052-pure-prime-layer-gap.py")["verify_gap"]
expected = {
    17: ((41, 53248), (138, 193752)),
    257: ((1, 2571), (37, 118147)),
    641: ((18, 1945), (6, 81)),
    65537: ((13, 19576202), (19, 2591)),
    274177: ((5, 3279), (51, 47270)),
    6700417: ((6, 74), (4, 39)),
    67280421310721: ((4, 42), (40, 245452)),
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
        assert min(center-1, 2-center) > radius
        assert gap(
            center-radius, center+radius, vertices, prime_candidate,
            base=p, budget=1, omit_three=True,
        ) == result
assert pure_gap(Fraction(1859,1000), Fraction(1860,1000)) == (200, 76240)
assert pure_gap(Fraction(1158,1000), Fraction(1179,1000), omit_three=True) == (14, 170073)
assert pure_gap(Fraction(1245,1000), Fraction(1252,1000), omit_three=True) == (19, 27479)
~~~

Thus both families have $a\le166$. Family 1 reduces to odd $a<14$, $a=8$, or $a=2m$ with $m=1,9$ or prime $m\le83$. Family 2 also allows $a=4,12$ in the finite check.

## Both factors large

Family 3 needs no prime-index restriction. The bound $D\le2^a+1$ implies $a\ge14$. Let $K=10001/10000$. At $k=2$, remove the pure component $5\to3$, of abundance $8/5$, and remove the charged paths. The residual pure forest omits 3 and has abundance in $[1158/1000,1179/1000)$ by
$$
\frac{5}{8}\frac{18593/10000}{(1+2^{-14})K^2}>\frac{1158}{1000},
\qquad
\frac58\frac{1860}{1000}<\frac{1179}{1000}.
$$
The [pure no-3 gap](erdos1052-prime-transfer-intervals.py) excludes this interval. At any other dyadic part, if a copy of either prime is spent directly at the seed, erase the remaining charged path at a cost at most $K$. The pure gap $[1859/1000,1860/1000)$ applies by the same direct-phase inequality as in family 2. Otherwise the initial factor consists entirely of simple primes. At $k=4$ the simple initial 17 twice supplies 3. For odd $a$ or $k\ge8$, isolate the simple terminal 3 and erase at most two charged paths. The upper bound
$$
\frac43\frac{34}{33}K^2\frac{1319}{1000}
<
\frac{18593/10000}{1+2^{-14}}
$$
from the pure no-3 cap gives the contradiction.

The same proof excludes $2-2^{-36}\le W(D)<2$ whenever $p,q\ge10^{12}$. Here $a\ge79$ and $K=10^{12}/(10^{12}-1)$. At $k=2$, the residual pure abundance lies in the existing no-3 gap $[1245/1000,1252/1000)$. A direct seed copy outside $k=2$ puts the erased forest in the [pure gap immediately below 2](erdos1052-terminal-prime-bounds.md#a-strict-abundance-gap-for-pure-forests), since
$$
\frac{2-2^{-36}}{(1+2^{-79})K}>2-\frac1{20000000000}.
$$
The no-3 cap handles the phases with no direct seed copy as above.

## Exact binary closure

The finite replay uses the [same relaxed discovery and exact supply check](erdos1052-semiprime-signed-uniform-bound.md#exact-binary-closure-at-the-remaining-exponents). Discover every possible $q$ while stopping at $p$ only, then impose the exact simple and repeated counts on each eligible pair. Every successor factorization used is checked by multiplication and certified primality. The non-Fermat test is exact because an odd prime divides a Fermat number if and only if the order of 2 is a power of two.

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

nonfermat(p) = Mod(2,p)^(2^valuation(p-1,2)) != 1;

candidate_bases(parts,p,family) = {
    my(todo=List(parts), seen=Map(), candidates=List(), f, r);
    while(#todo,
        f=checked_factor(todo[#todo]); listpop(todo);
        for(i=1,matsize(f)[1],
            r=f[i,1];
            if(r<=2 || r==p || mapisdefined(seen,r),next());
            mapput(seen,r,1); listput(todo,r+1);
            if(family==1,
                if(r>=101 && (r%3==1 || nonfermat(r)),listput(candidates,r)),
                if(r>=10001 && r>p &&
                   (p>=65537 || r%3==1 || nonfermat(r)),listput(candidates,r))
            );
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
    my(small=[11,13,19,23,29,31,37,41,43,47,53,59,61],
       fermat=[17,257,641,65537,274177,6700417,67280421310721],
       orders=[4,8,32,16,64,32,64],
       base_exponents=List([1,3,5,7,9,11,13,2,8,18]));
    for(i=1,#small,if(!isprime(small[i]) || !nonfermat(small[i]),error("small prime")));
    for(i=1,#fermat,
        if(!isprime(fermat[i]) || Mod(2,fermat[i])^orders[i]!=-1,error("Fermat prime"))
    );
    forprime(l=3,83,listput(base_exponents,2*l));
    for(family=1,2,
        my(exponents=Set(Vec(base_exponents)), ps=if(family==1,small,fermat),
           p,q,m,a,parts,qlist,tests=List(),hits=List(),dyadic);
        if(family==2,exponents=Set(concat(exponents,[4,12])));
        if(#exponents!=30+2*family,error("exponent count"));
        for(j=1,#exponents,
            a=exponents[j];m=a/2;
            parts=if(a%4==2,[2^m+2^((m+1)/2)+1,2^m-2^((m+1)/2)+1],[2^a+1]);
            if(vecprod(parts)!=2^a+1,error("seed product"));
            for(i=1,#ps,
                p=ps[i];
                qlist=candidate_bases(parts,p,family);
                for(k=1,#qlist,
                    q=qlist[k];dyadic=2^logint(p*q,2);
                    if(family==1,
                        if(20*p*q<39*dyadic,next()),
                        if(10000*p*q<18593*dyadic || 1000*p*q>=1860*dyadic,next())
                    );
                    listput(tests,[a,p,q]);
                    if(binary_ok(parts,p,q),listput(hits,[a,p,q]));
                )
            )
        );
        if(family==1,
            if(#tests!=136 || Vec(hits)!=[[18,37,109]],error("family 1 result")),
            if(Vec(tests)!=[[142,6700417,4999465853]] || #hits,error("family 2 result"))
        );
        print("family ",family,": ",#tests," candidates, survivors ",Vec(hits));
    );
}
~~~
