# Three residual rows: repeated suppliers of high-cost simple rows

Under the existing compressed-supplier decomposition and the cited exact
certificates, the following configuration cannot occur in a unitary perfect
number. There are exactly three distinct odd residual bases. A residual row
at a simple prime \(q\) has \(v_2(q+1)\ge2\), and its unique incoming copy
is supplied by a repeated residual row \(p^e\), where \(p\ne q\) and
\(e\ge2\). The standard residual-closure and exact-capacity hypotheses of
the linked reductions apply.

This statement covers neither a high-cost row supplied by a simple row nor
more than three residual bases. It is not a solution of Erdős 1052. The
proof combines earlier informal arguments and exact computational
certificates; it has not been formalised in Lean.

## Exhaustive split

Since \(q\equiv3\pmod4\), \(-1\) is not a square modulo \(q\).
But \(q\mid p^e+1\), so \(e\) cannot be even. Thus \(e\ge3\) is odd.
The simplicity and unique incoming capacity of \(q\) give
\(v_q(p^e+1)=1\).

1. If \(q\mid p+1\), the [nonprimitive reduction](erdos1052-k3-nonprimitive.md)
   gives the terminal Mersenne family, which the [terminal sieve](erdos1052-terminal-mersenne-sieve.md) excludes.
2. If \(q\nmid p+1\) and \(v_2(p+1)=1\), the [cost-one reduction](erdos1052-k3-cost-one-primitive.md) gives the transfer-25 ledger, and its unrestricted binary completion is excluded there.
3. If \(q\nmid p+1\) and \(v_2(p+1)\ge2\), the [higher-cost reduction](erdos1052-k3-higher-cost-primitive.md) forces either the already-excluded terminal family or a Mersenne supplier \(p=2^d-1\).

For the Mersenne supplier, the [cofactor split](erdos1052-k3-mersenne-supplier.md) excludes the branch where the third base occurs in the cofactor. When the cofactor is prime, the [repeated-third-row exclusion](erdos1052-repeated-mersenne-exclusion.md) closes the repeated third row; the simple third row is closed below.

## The final simple third row

The prime-cofactor reduction gives odd-prime \(e\), distinct odd primes
\(p,q,r\), and
\[
 q=\frac{p^e+1}{p+1},\quad q+1=2^c r,\quad
 r+1=2^z p^v,\quad D=p^{e-v}>1.                         \tag{1}
\]
Here \(c,z\ge1\), \(p\) is the sole repeated odd base, and the binary
origin exponent is \(a\ge1\).

If \(v>0\), then \(q\equiv1\pmod p\) and \(r\equiv-1\pmod p\).
Equation (1) gives \(2^{c-1}\equiv-1\pmod p\). For a Mersenne prime
\(p=2^d-1>3\), the prime exponent \(d\) is odd and
\(\operatorname{ord}_p(2)=d\); its odd-order subgroup cannot contain
\(-1\). Thus positive return with \(p>3\) is impossible. The existing
[p=3 classification](erdos1052-p3-classification.md) excludes positive
return for \(p=3\) as well.

If \(v=0\) and \(a\le13\), then \(D=p^e\le2^a+1\le8193\). The only
Mersenne-prime/odd-prime-exponent pairs are
\((p,e)=(3,3),(3,5),(3,7),(7,3)\). Their \(q+1\) values are respectively
\(8,62=2\cdot31,548=4\cdot137,44=4\cdot11\). Only \((3,5)\) gives a
prime \(r\) with \(r+1\) a power of two: it is \(r=31\), with \(q=61\).
A separate [finite exact replay](erdos1052-k3-simple-mersenne-small.md)
checks the small-\(a\) local system directly, including \(p=3,v>0\).

If \(a\ge14\), the existing [sole-repeated-base certificate](erdos1052-sole-core-terminal-exclusions.md) reduces the Mersenne base to \(p=3\); the p=3 classification again leaves only \(3^5,61,31\), with transfer \(243\). The [uncapped gap certificate](erdos1052-uncapped-243-gap.md) and its independent finite Pratt replay exclude this core for every \(a\). Hence (1), and therefore the complete stated repeated-supplier configuration, is impossible.

The cited chain includes the earlier residual decomposition and sole-base
certificate, the positive-return modular replay, the cited complete Pillai
classification, the terminal and transfer-25 exclusions, the repeated-third
Mersenne exclusion using logarithmic bounds, and the new uncapped gap and
finite Pratt checks. Their hypotheses are part of this theorem's scope.
