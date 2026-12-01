# Exact exclusions for low binary transfers

Write the binary exponent as \(a\), the odd transfer as \(D\),
and its mantissa as \(T=D/2^j\), with \(j=\lfloor\log_2 D\rfloor\).
The binary forest has abundance \(T/(1+2^{-a})\).

## Prime-power and squarefree indices spend transfer

Write \(a=km\) with \(k\) a power of two and \(m\) odd. In the
[cyclotomic decomposition](erdos1052-compressed-suppliers.md#the-budget-of-a-layer)
let \(D_d\) denote the odd transfer of the layer indexed by
\(d\mid m\). These transfers multiply to \(D\). Put
\(J=\Omega(D/D_1)\), where \(\Omega\) counts prime factors with
multiplicity. Thus \(J\) counts the units of valuation available
outside the initial layer.

For \(k\ge4\), the [negative-layer certificate](erdos1052-pure-prime-square.md)
shows that a negative layer can be pure only if
\(315\mid d/\operatorname{rad}(d)\). Thus every prime-power index
spends a transfer unit, and \(\Omega(m)\le J\).

If \(T\le 2/(1+2^{-k})\), every layer with positive Möbius sign
also spends a unit. Indeed, with \(D_d=1\) its abundance would
be \(2^{C_d-k\varphi(d)}\exp(-g_d)\). For \(g_d>0\), abundance at
least 1 forces the integer \(C_d-k\varphi(d)\) to be at least
1. The bound \(\exp(g_d)\le1+2^{-k}\) then gives abundance at least
\(2/(1+2^{-k})\), while each layer has abundance strictly below \(T\).
The threshold is at least \(32/17\) for \(k\ge4\).

Consequently every noninitial squarefree layer and every
prime-power layer spends a unit. With \(e_\ell=v_\ell(m)\) and
\(m>1\), this gives
\[
  2^{\omega(m)}-1+\sum_{\ell\mid m}(e_\ell-1)\le J .
\]
There is an independent bound. Write \(M=m/\operatorname{rad}(m)\)
and put \(Z=0\) if \(315\nmid M\), \(Z=\tau(M/315)\) otherwise.
Then
\[
  \tau(m)-1-Z\le J.
\]
The certificate also gives \(Z=0\) for \(4\le k\le1024\)
regardless of \(M\). Indeed at each eligible reduced index
\(b=d/\operatorname{rad}(d)\)
dividing \(M\), at most one pure negative layer can occur.
Two would require the same Mersenne terminal, contrary to layer
disjointness. In particular every noninitial layer spends transfer
when \(315\nmid M\). For general \(T<2\), the right inequality
weakens to \(\tau(m)-2-Z\le J\) since two pure positive layers
would have combined abundance at least \((32/17)^2>2\).

Any upper bound on \(J\) obtained by subtracting known charges
in the initial layer is sufficient for these tests. With no
unit left, \(a=k\). With one unit left and \(k\ge4\), the bound
\(\Omega(m)\le J\) leaves only \(m=1\) or an odd prime.

The same [negative-layer certificate](erdos1052-pure-prime-square.md#pure-negative-layers-at-k1)
covers the smaller dyadic parts. At \(k=1\), any pure negative
layer has squarefree index divisible by 15. With \(v_3(D)\le1\)
there are no pure negative layers, and if \(T\le4/3\) then
\(\tau(m)\le J+1\). At \(k=2\), any pure negative layer has
index 3 or reduced index \(b\equiv-1\bmod1260\). Thus all
negative layers spend transfer when the prime factors of
\(m\) are all 1 modulo 3. With \(T\le8/5\) this gives
\(\tau(m)\le J+1\) in that case as well.

If \(k=2\) and \(D\) is coprime to 15, the initial chain
\(5\to3\) contributes \(8/5\). A pure positive layer would
also have abundance at least \(8/5\), so every positive
layer spends transfer throughout this branch. For \(m>1\),
this yields the pointwise bound
\[
  2^{\omega(m)-1}-1
   +\omega(m)-\mathbf{1}_{3\mid m}
   +\sum_{\ell\mid m}\left\lfloor\frac{v_\ell(m)-1}{2}\right\rfloor
  \le J .
\]
The three terms count distinct layers: nonempty even
squarefree indices, prime indices other than 3, and odd
prime-power indices \(\ell^j\) with \(j\ge3\). In the
last group, \(b=\ell^{j-1}\equiv1\bmod4\) cannot be
\(-1\bmod1260\). For instance, with two transfer units
available, \(m\) has at most two distinct primes, and
any two-prime support must include 3.

## Exact finite replay

Now assume \(3\nmid D\) and \(1<T<4/3\). The binary forest has no
simple vertex 3 and therefore no simple vertex \(p\equiv2\pmod3\),
since that vertex would supply 3. In particular \(a\) is even.
The [replay](erdos1052-low-transfer-exclusions.py) applies five
necessary tests to each odd \(D\) in this range.

1. The Fermat factor \(F=2^k+1\) divides \(2^a+1\). Its full
   part supported on primes \(2\bmod3\) must divide \(D\) and
   is nontrivial. Thus some prime \(p\mid D\), \(p\equiv2\bmod3\),
   has \(\operatorname{ord}_p(2)=2k\). For each possible \(k\),
   modular exponentiation finds the compulsory valuations in
   \(F\) at primes dividing \(D\). A valuation exceeding its
   budget rules out that \(k\), as does a known part of \(F\)
   with residue other than 2 modulo 3. In a valid case the
   omitted primes of \(F\) all have residue 1.
2. For \(k\le32\), factor \(F\) and follow its simple successors.
   This partial closure collects charges and dyadic cost. A
   simple vertex must have valuation one, be supplied only
   once and be 1 modulo 3. If the partial cost is \(c\), the
   full binary cost \(a-j\) must be at least \(c\).
3. Remove charged paths from the binary forest as in the
   [pure gap argument](erdos1052-prime-transfer-spectrum.md#removing-charged-paths).
   If a vertex \(v\) returns \(p\), then \(v+1=hp\) with
   \(h\) even. The residue \(v\equiv1\bmod3\) forces
   \(h\equiv2\bmod6\) for \(p\equiv1\bmod3\), and
   \(h\equiv4\bmod6\) for \(p\equiv2\bmod3\). A target abundance
   \(S\) also forces \(v>1/(S-1)\). For each \(p\),
   the verifier enumerates successive eligible supplier sizes,
   skipping verified composites. For an indirect budget \(e\),
   multiply the path-loss bounds \((v+1)/(v-1)\) for the first
   \(e\) such sizes. Actual charged vertices assigned to one
   prime are distinct. Direct valuations of \(F\) consume
   transfer without needing deletion.
4. The same test applies outside the initial layer, whose
   exact abundance for \(k\le32\) is \(A_1=2^cD_1/F\);
   the outside target is \(S=T/A_1\) and its available
   transfer is \(D/D_1\). In either test, the pure remainder
   omits 3. If a certified gap \([L,U)\) satisfies \(S/K>L\)
   and \(S\le U\), then \(2^a<L/(S/K-L)\).
5. For a single remaining return at \(q\), the outside target
   \(S\) is the dyadic mantissa of \(q(2^k+1)\): the exact
   formula \(S=qF/2^{j+c}\) and \(1<S<4/3\) fix the shift
   \(j+c\). For 20 pairs \((k,q)\) the replay certifies the
   one-return gap \([S(1-2^{-24}),S)\) with vertices restricted
   to \(1\bmod3\), giving \(a<24\).
   An exhausted layer budget gives the additional bound
   \(a=k\) when \(k\ge4\). When the resulting upper bound is at
   most 32, close every possible full seed and check the exact
   balance. All other branches stay unresolved.

All comparisons use integers or rational numbers, and the script
replays the pure gaps. For \(D\le250{,}000\), it rules out
24,279 of 29,126 transfers in this range. Through \(10^6\) it rules
out 96,972 of 116,508, leaving 19,536 unresolved. Unresolved
transfers include any compatible binary closures for which the
residual components have yet to be checked. There is no bound
on the terminal count in the tests or their conclusions.

```sh
python3 erdos1052-low-transfer-exclusions.py
python3 erdos1052-low-transfer-exclusions.py --limit 1000000
```
