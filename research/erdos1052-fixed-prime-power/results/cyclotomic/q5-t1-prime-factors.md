# Prime factors of the height-one binary odd part at core height two

Suppose an H2 witness has repeated part \(5^e\), with \(v_2(e)=2\),
and binary exponent \(a=2m\), \(m\) odd. Every prime divisor of
\(m\) below 1523 belongs to \(\{3,11\}\). Also \(33\nmid m\),
\(121\nmid m\), and \(27\nmid m\). At \(e=556\), at least one
prime divisor of \(m\) is therefore at least 1523, and \(a\ge3046\).
[Source](check_q5_t1_prime_factors.py) · [Output](q5-t1-prime-factors.out)

For any prime \(\ell\mid m\), the binary seed inherits
\(4^\ell+1\). If \(\ell=5\), its ordinary terminal 41 must
supply ordinary 3. The known exclusion of
\(a\equiv10\pmod{20}\) for \(q=5\) rules out this case.
For \(\ell\ne5\), split the inherited factor into its two
Aurifeuillean factors and remove the single copy of 5.
For \(\ell\equiv5,7\pmod8\), both resulting factors are
\(2\bmod3\). They are relatively prime, since the original
two odd factors differ by a power of 2. Hence two distinct
ordinary primes congruent to \(2\bmod3\) supply ordinary 3
twice. The surviving indices are \(1,3\pmod8\).
[Hargrave's height-one exclusion](https://doi.org/10.5281/zenodo.24713536) · [Aurifeuillean residue calculation](q5-t1-charge-bounds.md)

The replay excludes all 113 eligible prime indices
\(13\le\ell<1523\) by inherited ordinary supplier collisions,
repeated factors in a shift, or an intersection with the
mandatory core subtree \(313\to157\to79\). For example, at
\(\ell=19\) both 229 and 457 divide \(4^{19}+1\), and 457
also supplies 229. At \(\ell=283\), the 85-digit divided
Aurifeuillean prime proved in the earlier R1 screen supplies
449, and \(449+1\) contains \(3^2\). The primality
certificates use trial division for small labels and
partial Pocklington for large labels. Cunningham data
were used to discover seed factors. Every divisibility
needed here is checked on the actual integers.
[Cunningham tables](https://homes.cerias.purdue.edu/~ssw/cun/pmain1126a.txt) · [Earlier R1 certificates](r1-prime-m.md)

If \(33\mid m\), the two inherited ordinary primes 13
and 2113 each supply 7. If \(121\mid m\), the ordinary
prime 91961 divides \(4^{121}+1\), and its shift contains
\(3^2\). The earlier collision through 246241 excludes
\(27\mid m\). Thus an odd part supported only on small
prime divisors would be \(3,9\), or 11, since \(a\ge5\).
The first two cases are excluded at \(e=556\) by the
[exponent-three power analysis](q5-t1-nine-factor.md).

## Excluding m = 11 at e = 556

The seed \(4^{11}+1=5\cdot397\cdot2113\) has ordinary
closure \(\{397,2113,199,151,7,19\}\), with charge four
including the seed 5. This determines all binary labels and
the normalized binary gain. The exact core dyadic span
is \(\lfloor\log_2(5^4)\rfloor=9\). The mandatory subtree
spends six of these bits, so at most three remain.

Put \(P=(5^{556}+1)/626\). The exact base-two Fermat
witness proves \(P\) composite, so squarefreeness requires
at least two additional terminal components. Each root
\(p\mid P\) satisfies
\(\operatorname{ord}_p(5)=1112\). Consequently
\(p\equiv1\pmod{1112}\), and \(v_2(p+1)=1\).
If \(p\) were a leaf, it would equal \(2\cdot5^j-1\).
Reduction modulo 139 implies \(69\mid j\). An odd \(j\)
makes \(p\) divisible by 3, impossible for this large root.
The four positive even possibilities through \(j=556\)
give labels coprime to \(P\), and \(j=0\) gives 1.
Thus each remaining component uses at least two bits of
span, exceeding the three available. This argument also
applies when ordinary 3 lies in the core.
[Primitive component calculations](q5-e556-primitive-components.md)
