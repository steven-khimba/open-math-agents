# A semiprime transfer exclusion covering 82.338% of mantissa pairs

Let $D=pq$ be the binary transfer of a unitary perfect number, with primes $p,q\ge10000$, allowing equality. Exclude from the admissible primes those which are $2\bmod3$ and have order a power of two for base 2. These are precisely the primes $2\bmod3$ that divide some initial Fermat factor $2^k+1$, for $k$ a power of two. Use $M(n)=n/2^{\lfloor\log_2 n\rfloor}$ for the dyadic mantissa of an integer $n$. The criterion below rules out all binary exponents for an explicit subset of $(M(p),M(q))\in[1,2)^2$. The subset has area at least $884100570/1073741824$, or 82.338% rounded down.

## Interval criterion

Use the certified half-open intervals $[L,U)$ in [PURE_GAPS and NO_THREE_GAPS](erdos1052-prime-transfer-intervals.py), with endpoints divided by 1000. Put

$$
B=\frac{10000}{9999},\quad
K=B^2,\quad
\tau=1+2^{-94},\quad
\delta=2^{-22},\quad W=M(pq).
$$

Define four open sets, intersected with $(1,2)$:

- $I$ is the union of $(LK\tau,U)$ for ordinary pure gaps.
- $J_3$ contains $(1,4/3)$ and the intervals $((4/3)(514/513)LK\tau,(4/3)U)$ for pure gaps omitting 3.
- $J_5$ contains $(1,8/5)$ and the intervals $((8/5)LK\tau,(8/5)U)$ for pure gaps omitting 3.
- $H$ is the union of $(LB(1+\delta),U(1-\delta))$ for pure gaps omitting 3.

The criterion is that $W\in I\cup J_3$ and at least one of the following holds:

1. $W\in I\cup J_5$.
2. Both statements are satisfied: $M(p)\in H$ or $M(5q)\in H$, and $M(q)\in H$ or $M(5p)\in H$.

No upper bound on the number, width or depth of simple trees is needed.

## Why the criterion excludes $a\ge94$

Write $a=v_2(n)=km$ with $k$ a power of two and $m$ odd. The simple binary abundance is $A=W/(1+2^{-a})$. To erase one valuation unit at a repeated base $r$, delete a simple supplier of that unit and its simple ancestors. A row supplying $r$ is at least $2r-1$, and the ancestry [telescopes](erdos1052-semiprime-mantissa-exclusion.md#erasing-one-transfer-unit) to an abundance factor at most $r/(r-1)$. A direct factor of the seed needs no deletion. The remaining forest is closed under simple children, so after erasing both units it is pure. Its abundance is at least $W/(K\tau)$ and below $W$. Therefore $W\in I$ excludes every phase.

At $k=1$ the initial 3 is a simple terminal. At $k\ge2$ every prime dividing the initial seed $2^k+1$ has order $2k$ and any direct repeated factor of this seed is $1\bmod3$ by the eligibility condition. Since the seed is $2\bmod3$, some simple seed root $u$ is $2\bmod3$ and supplies simple 3. At $k=4,8,16,32,64$ there is already a collision: the relevant seed roots are respectively $17,257,65537,641,67280421310721$. The roots 17, 65537 and 67280421310721 would each supply $3^2$ or more. At $k=8$, $257+1=2\cdot3\cdot43$ and $43+1=4\cdot11$, yielding a second copy of 3 from 11. At $k=32$, $641+1=2\cdot3\cdot107$ and $107+1=4\cdot3^3$. The large seed roots in the list are $2\bmod3$, hence simple. The small roots and the listed smaller successors are below 10000 and are also simple.

At $k\ge128$ the root $u$ supplying 3 is $1\bmod8$. The quadratic character of 2 implies its order $2k$ divides $(u-1)/2$, hence $u\ge4k+1\ge513$. Remove $u$ as well as 3, at a cost factor at most $(514/513)(4/3)$, and erase the charged paths. No retained vertex has a removed simple child. The resulting pure forest omits 3 and its abundance lies between $W/((4/3)(514/513)K\tau)$ and $W/(4/3)$. The same bounds hold at $k=1$, where there is no supplier to delete. Thus $W\in J_3$ excludes those two phases.

At $k=2$ the [pointwise semiprime shape theorem](erdos1052-semiprime-shapes.md#pointwise-shapes-when-omegad2) leaves $m=1$, an odd prime $\ell$, or $9$ with $D=4033$. For $a\ge94$ only $\ell\ge47$ is possible. The initial chain $5\to3$ is pure and supplies neither unit. Removing it costs exactly $8/5$. Erasing both charged paths gives the obstruction $W\in J_5$.

Alternatively, [each of the two signed halves at $\ell$ spends a unit](erdos1052-signed-layer-transfer-lower-bound.md#every-prime-index-layer-at-least-seven-spends-both-units), so the units at $p,q$ belong to different halves. Put $x=2^{(\ell-1)/2}$. The half spending $r$ has seed factor $2^\ell\rho/j$, where $\rho=1\pm x^{-1}+1/(2x^2)$ and $j$ is 1 for the undivided half and 5 for the divided half. Then $|\rho-1|<\delta$. If $M(jr)\in H$, $M(jr)/\rho$ is in $(1,2)$ and must be the exact dyadic normalization of $jr/\rho$, which is the half's simple abundance. This conclusion also holds if $r$ is supplied directly in that half's seed, by cancellation of the direct factor. Erase that one unit, losing at most the factor $B$. The remaining pure abundance is at least $M(jr)/(B(1+\delta))$ and below $M(jr)/(1-\delta)$. The forest omits 3, so the gap constituting $H$ is a contradiction. The two disjunctions exclude both assignments of the units to the signs. If $p=q$, the argument assigns the two copies of that prime to separate halves.

## The finite check and the grid

For $a<94$ the phase reductions above leave just 36 exponents. At $k=1$, the shape theorem gives $a=1,\ell,\ell^2$. The seed supplies $3^{1+v_3(a)}$, so $3\nmid a$ since $3\nmid D$. At $k=2$ we use $a=2\ell$ for $7\le\ell\le46$: $a=2,6$ give seeds smaller than $D$, and $a=10$ would force a direct repeat at 5. The $m=9$ exception has transfer below the cutoff.

Traverse every odd factor of the seed and of the successors, ignoring repeat status and duplicate supply. Each possible binary repeated recipient is in that finite directed graph, since the supplier path up to its occurrence has only simple vertices. Check the exact binary forest for each candidate pair, stopping at $p,q$ and checking their two demanded units and every simple valuation. The five surviving binary candidates all lie outside $I\cup J_3$. The finite proof only needs this fact. It does not assert that any of those five binary forests has a unitary perfect completion.

Dividing each side of the mantissa square into 32768 equal intervals and accepting only rectangles lying wholly inside the criterion certifies $884100570$ of $1073741824$ rectangles. The code checks the full intervals of possible products $M(p)M(q)$ and the full mantissa intervals for each signed assignment. It discards rectangles whose product interval crosses a normalization boundary. A signed assignment that crosses its own normalization boundary can still be excluded by an independent test.

By the [prime number theorem in arithmetic progressions](https://academic.oup.com/qjmath/article/74/4/1505/7240642), the admissibility restriction discards a vanishing fraction of primes in large dyadic blocks. Indeed, for each fixed $h$ there are only finitely many primes with order a power of two below $2^h$, and all the remaining primes with order a power of two are $1\bmod 2^h$. Let $h$ tend to infinity after taking the size of the block to infinity. Prime counts in each fixed mantissa interval of a block are asymptotic to its fraction of the full block. Thus the same area is a lower bound for the limiting lower fraction of excluded products when each prime factor is taken from a dyadic block and the two block sizes tend to infinity.

### Exact finite closure

~~~gp
cache=Map();
checked_factor(n) = {
  my(f); if(mapisdefined(cache,n,&f),return(f));
  f=factorint(n); if(factorback(f)!=n,error("factor"));
  for(i=1,matsize(f)[1],if(!isprime(f[i,1]),error("prime")));
  mapput(cache,n,f); f
};
eligible(p)={
  my(o);
  if(p<10000,return(0));
  if(p%3==1,return(1));
  o=znorder(Mod(2,p)); o!=2^valuation(o,2)
};
reachable(parts)={
  my(todo=List(parts),seen=Map(),cand=List(),f,p);
  while(#todo,
    f=checked_factor(todo[#todo]); listpop(todo);
    for(j=1,matsize(f)[1],
      p=f[j,1];
      if(p<=2 || mapisdefined(seen,p),next());
      mapput(seen,p,1); listput(todo,p+1);
      if(eligible(p),listput(cand,p))
    )
  );
  Set(Vec(cand))
};
binary_ok(parts,p,q)={
  my(todo=List(parts),seen=Map(),r,v,f,needp=if(p==q,2,1),needq=if(p==q,0,1));
  while(#todo,
    f=checked_factor(todo[#todo]); listpop(todo);
    for(j=1,matsize(f)[1],
      r=f[j,1]; v=f[j,2];
      if(r<=2,next());
      if(r==p,needp-=v;if(needp<0,return(0));next());
      if(r==q,needq-=v;if(needq<0,return(0));next());
      if(v!=1 || mapisdefined(seen,r),return(0));
      mapput(seen,r,1); listput(todo,r+1)
    )
  );
  needp==0 && needq==0
};
{
  my(exps=List([1,25,49]),tests=0,survivors=List(),a,parts,C,p,q,
     expected=[[58,107367629,536903681],[67,281833,6713103182899],
               [67,7327657,6713103182899],[71,14102411,13952598148481],
               [71,56409643,13952598148481]]);
  forprime(l=5,93,listput(exps,l));
  forprime(l=7,46,listput(exps,2*l));
  exps=Set(Vec(exps));
  if(!isprime(67280421310721) || (2^64+1)%67280421310721 ||
     eligible(67280421310721) || eligible(65537),error("initial seed"));
  for(i=1,#exps,
    a=exps[i];
    parts=if(a%4==2,[2^(a/2)+2^((a+2)/4)+1,2^(a/2)-2^((a+2)/4)+1],[2^a+1]);
    if(vecprod(parts)!=2^a+1,error("seed"));
    C=reachable(parts);
    for(j=1,#C,for(k=j,#C,
      p=C[j]; q=C[k]; tests++;
      if(binary_ok(parts,p,q),listput(survivors,[a,p,q]))
    ))
  );
  if(#exps!=36 || tests!=209 || Vec(survivors)!=expected,error("finite search"));
  print("36 exponents, 209 candidates, five binary survivors");
}
~~~

### Exact interval count

Run from the research directory. This uses the already certified list of pure gaps without rerunning its forest search.

~~~python
from bisect import bisect_right
from fractions import Fraction as Q
from runpy import run_path

gaps = run_path("erdos1052-prime-transfer-intervals.py")
union = gaps["union"]
B = Q(10000, 9999)
K = B**2
delta = Q(1, 2**22)
tau = 1 + Q(1, 2**94)

def cover(intervals):
    intervals = union(intervals)
    lower = [a for a, _ in intervals]
    upper = [b for _, b in intervals]

    def contains(a, b):
        i = bisect_right(lower, a) - 1
        return i >= 0 and a > lower[i] and b < upper[i]

    return contains

def scale(gap_list, c, inflation):
    return [(Q(1), c)] + [
        (c * inflation * tau * Q(a, 1000), c * Q(b, 1000))
        for a, b in gap_list
    ]

common = scale(gaps["PURE_GAPS"], Q(1), K)
outside_two = cover(common + scale(gaps["NO_THREE_GAPS"], Q(4, 3), K * Q(514, 513)))
signed = cover([
    (Q(a, 1000) * (1 + delta) * B, Q(b, 1000) * (1 - delta))
    for a, b in gaps["NO_THREE_GAPS"]
])

for p, q in (
    (107367629, 536903681),
    (281833, 6713103182899),
    (7327657, 6713103182899),
    (14102411, 13952598148481),
    (56409643, 13952598148481),
):
    transfer = p*q
    w = Q(transfer, 2**(transfer.bit_length()-1))
    assert not outside_two(w, w)

def normalize(lo, hi):
    while lo >= 2:
        lo /= 2
        hi /= 2
    return (lo, hi) if hi < 2 else None

def count_grid(size):
    def product_bounds(intervals):
        bounds = []
        for denominator in (size**2, 2*size**2):
            for lo, hi in intervals:
                hi = hi*denominator
                first = int(lo*denominator) + 1
                last = (hi.numerator + hi.denominator - 1)//hi.denominator - 1
                bounds.append((first, last))
        return bounds

    def column_ranges(x, bounds):
        # A cell's extreme products are x*y and (x+1)*(y+1).
        for lo, hi in bounds:
            start = max(0, (lo+x-1)//x-size)
            end = min(size, hi//(x+1)-size)
            if start < end:
                yield start, end

    def intersections(left, right):
        i = j = 0
        while i < len(left) and j < len(right):
            a, b = left[i]
            c, d = right[j]
            if max(a, c) < min(b, d):
                yield max(a, c), min(b, d)
            if b <= d:
                i += 1
            else:
                j += 1

    row_types = []
    prefixes = [[0] for _ in range(4)]
    for i in range(size):
        lo, hi = 1 + Q(i, size), 1 + Q(i+1, size)
        raw = signed(lo, hi)
        normalized = normalize(5*lo, 5*hi)
        divided = normalized is not None and signed(*normalized)
        row_types.append(int(raw) + 2*int(divided))
        # If both tests pass in a row, all columns pass the signed test.
        for index, valid in enumerate((raw and divided, raw, divided, True)):
            prefixes[index].append(prefixes[index][-1]+valid)

    general_bounds = product_bounds(union(common + scale(
        gaps["NO_THREE_GAPS"], Q(4, 3), K * Q(514, 513)
    )))
    twice_bounds = product_bounds(union(common + scale(
        gaps["NO_THREE_GAPS"], Q(8, 5), K
    )))
    count = 0
    for i, row_type in enumerate(row_types):
        x = size+i
        prefix = prefixes[row_type]
        general = list(column_ranges(x, general_bounds))
        count += sum(prefix[b]-prefix[a] for a, b in general)
        twice = list(column_ranges(x, twice_bounds))
        for a, b in intersections(general, twice):
            count += (b-a) - (prefix[b]-prefix[a])
    return count

assert count_grid(1024) == 823407
size = 32768
count = count_grid(size)
assert count == 884100570
print(f"{count}/{size**2} rectangles certified")
~~~
