# A fixed-sieve bound for coupled binary cylinders

Let \(\mathcal E\) denote the positive mantissas of all
eventually neutral pure prime rays in the repeated-3 setting.
No bound on gaps, the starting primes, or the length of the
pre-neutral part is imposed. There is a fixed \(\delta<1/3\)
such that \(\dim_{\rm H}\mathcal E\le\delta\).
The products of two or three elements of \(\mathcal E\)
also have Hausdorff dimension at most \(2\delta\) or
\(3\delta\), respectively. In particular these product sets
have Lebesgue measure zero.

For every fixed \(R>0\), after choosing compact positive
leading windows and the finite initial parts of the two rays,
an exact cylinder sweep for \(\lambda_1\lambda_2=R\)
has \(O(2^{\delta n})\) candidate pairs of depth \(n\),
uniformly over the two infinite gap words. This is a
counting restriction. It does not assert emptiness of a
particular rational fibre.

## The signed sieve

Read the binary prefixes of a positive mantissa \(\lambda\).
At a binary zero, \(p=1+\lfloor2^t\lambda\rfloor\) is the
actual odd prime at that mark. Once the ray is neutral,
the floor is 0 modulo 3. Once both this prime and its
preceding prime exceed a fixed odd \(\ell\), then
\[
            \lfloor2^t\lambda\rfloor\not\equiv-1,-2
                                                  \pmod\ell .
\]
The first residue would make \(p\) composite. The second
would make \(p+1=2^g p_{\rm preceding}\) divisible by
\(\ell\), which is impossible for a sufficiently late pure
step. Binary ones impose neither condition.

Take \(\ell\) in \(\{5,7,11,13\}\) and put
\(M=3\cdot5\cdot7\cdot11\cdot13=15015\).
A state \(r\) records the current floor modulo \(M\).
The next digit 1 always leads to \(2r+1\bmod M\).
Digit 0 leads to \(2r\bmod M\) only if it passes the
conditions above. Let \(c_j(r)\) count length-\(j\)
continuations from state \(r\) and set \(c_0(r)=1\).
Thus the next count is the sum of the allowed successor
counts. The [exact integer replay](check_prime_ray_cylinder_count.py)
gives
\[
              H=\max_r c_{150}(r)
                  =357131554027602<2^{50}.
\]
[Recorded output](prime-ray-cylinder-count.out)

Any fixed leading window and finite initial word beyond
which the tests apply have at most \(O(H^{n/150})\)
admissible depth-\(n\) prefixes, by grouping continuations
into 150-bit blocks. Put \(\delta=(\log_2 H)/150<1/3\).
A prefix determines a dyadic interval of length \(2^{-n}\),
so each of these classes has Hausdorff dimension at most
\(\delta\). Their countable union covers all of
\(\mathcal E\). For each fixed collection of \(k\)
classes, matching-depth product boxes are \(O(2^{k\delta n})\)
in number, and multiplication on the chosen compact windows
is Lipschitz. Taking the countable union proves the bound
for products.

## Exact paired sweep at a fixed product

Write a dyadic cylinder at depth \(n\) as
\([u/2^n,(u+1)/2^n]\).
With \(\lambda_1\) restricted to a compact positive
window, its inverse image into the partner coordinate
\(\lambda_2=R/\lambda_1\) has length \(O(2^{-n})\).
It meets only \(O(1)\) partner cylinders at depth \(n\).
Thus the pair enumeration uses \(O(2^{\delta n})\)
candidates, rather than the Cartesian product of the
two admissible lists.

For rational \(R\), the intersection condition is exactly
\[
                          uv\le R2^{2n}\le(u+1)(v+1).
\]
Both comparisons use integers after clearing the denominator
of \(R\). There is no change in count if one additionally
checks true primality at all exposed marks, requires the
actual pure recurrence, or rejects a prime repeated on
either ray. Those conditions only remove cylinders.
