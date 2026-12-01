# Exact exclusions for low binary transfers

Write the binary exponent as \(a\), the odd transfer as \(D\),
and its mantissa as \(T=D/2^j\), with \(j=\lfloor\log_2 D\rfloor\).
The binary forest has abundance \(T/(1+2^{-a})\).

## Every squarefree index spends transfer for \(k\ge8\)

Write \(a=km\) with \(k\) a power of two and \(m\) odd. In the
[cyclotomic decomposition](erdos1052-compressed-suppliers.md#the-budget-of-a-layer)
let \(D_d\) denote the odd transfer of the layer indexed by
\(d\mid m\). These transfers multiply to \(D\). Put
\(J=\Omega(D/D_1)\), where \(\Omega\) counts prime factors with
multiplicity. Thus \(J\) counts the units of valuation available
outside the initial layer.

Assume \(T\le 2/(1+2^{-k})\). Every layer with positive Möbius
sign must spend a unit. Indeed, with \(D_d=1\) its abundance
would be \(2^{C_d-k\varphi(d)}\exp(-g_d)\). For \(g_d>0\),
abundance at least 1 forces the integer \(C_d-k\varphi(d)\)
to be at least 1. The bound \(\exp(g_d)\le1+2^{-k}\) then gives
abundance at least \(2/(1+2^{-k})\). Each layer has abundance
at most that of the full binary forest, which is strictly
below \(T\). For all \(k\ge8\), the assumption holds uniformly
when \(T\le512/257\).

For \(k\ge8\) every negative layer with squarefree index also
spends a unit, by the
[negative-layer test](erdos1052-compressed-suppliers.md#consecutive-pure-layers-of-prime-power-index)
at reduced index \(b=1\). Hence for \(m>1\), writing
\(e_\ell=v_\ell(m)\) for its prime multiplicities,
\[
  2^{\omega(m)}-1
    +\sum_{\ell\mid m}\bigl(\lceil e_\ell/2\rceil-1\bigr)
  \ \le\ J .
\]
The first term counts the nonempty squarefree indices. In the
\(e_\ell\) prime-power layers for each \(\ell\), no two consecutive
layers can have zero return by the same negative-layer test.
At least \(\lceil e_\ell/2\rceil\) of those layers are therefore
charged, and the layer at \(\ell\) was already counted.

There is an independent bound
\[
  \tau(m)-\tau\bigl(m/\operatorname{rad}(m)\bigr)\le J.
\]
At every reduced index \(b=d/\operatorname{rad}(d)>1\),
the negative-layer test allows at most one pure layer. Two
would require the same Mersenne terminal, contrary to layer
disjointness. At \(b=1\) all noninitial layers have positive
return. Thus at most \(\tau(m/\operatorname{rad}(m))-1\) of
the \(\tau(m)-1\) noninitial layers are pure. Both inequalities
remain valid if \(J\) is replaced by any upper bound obtained
by subtracting known charges in the initial layer. If those
charges exhaust \(D\), then \(a=k\). With one unit left,
\(m\) is 1, an odd prime or the square of an odd prime.
In the prime-square case \(m=\ell^2\), the \(\ell\)-layer
spends that unit and the \(\ell^2\)-layer must be pure. The
negative-layer test requires both \(2^{k\ell+1}-1\) and
\(2^{k\ell+2}-3\) to be prime. It also gives
\(k\ell\not\equiv2\pmod3\) and \(k\ell\not\equiv1,4\pmod5\).
For \(k=8\) and \(\ell>5\), this leaves only
\(\ell\equiv11,29\pmod{30}\).

## Exact finite replay

Now assume \(3\nmid D\) and \(1<T<4/3\). The binary forest has no
simple vertex 3 and therefore no simple vertex \(p\equiv2\pmod3\),
since that vertex would supply 3. In particular \(a\) is even.
The [replay](erdos1052-low-transfer-exclusions.py) applies three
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
   Use \(K=\prod_{p\mid D}(p/(p-1))^{v_p(D)-v_p(F)}\), since
   charges already paid in the seed cannot be indirect.
   The remaining pure forest omits 3. If a certified gap
   \([L,U)\) satisfies \(T/K>L\) and \(T\le U\), then
   \(2^a<L/(T/K-L)\). Use the resulting upper bound along
   with the requirements that \(a/k\) be odd and that the
   partial dyadic cost fit. An exhausted layer budget gives
   the additional bound \(a=k\) when \(k\ge8\).
   When the resulting upper bound is at most 32, close every
   possible full seed and check the exact balance. All other
   branches stay unresolved.

All comparisons use integers or rational numbers, and the script
replays the pure gaps. For \(D\le250{,}000\), it rules out
23,870 of 29,126 transfers in this range. Through \(10^6\) it rules
out 95,150 of 116,508, leaving 21,358 unresolved. Unresolved
transfers include any compatible binary closures for which the
residual components have yet to be checked. There is no bound
on the terminal count in the tests or their conclusions.

```sh
python3 erdos1052-low-transfer-exclusions.py
python3 erdos1052-low-transfer-exclusions.py --limit 1000000
```
