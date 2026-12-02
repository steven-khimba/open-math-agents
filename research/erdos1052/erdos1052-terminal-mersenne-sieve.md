# A Fermat-prime sieve for the terminal Mersenne family

Consider the surviving three-row terminal family
\[
 r=2^z-1,\qquad p+1=2^d r,\qquad
 q=\frac{p^e+1}{p+1}=2^c-1,
\]
where `p,q,r,e` are odd primes, `d>=3`, and
`e=-1 mod 2^d`.  Then the following necessary conditions hold.

* The case `r=3` is impossible.
* Otherwise
  \[
  d\equiv1\pmod {32},\qquad
  (z,c)\equiv(1,1)\text{ or }(-1,-1)\pmod {32}.
  \]
* A further exact sieve modulo 641 leaves only
  \[
  (d,z,c)\pmod {64}\in
  \{(1,1,1),(1,33,1),(1,33,33),
    (1,63,63),(33,1,1),(33,1,33)\}.
  \]
  In particular `z` is never 31 modulo 64.
* Consequently `d>=33` and `z,c>=127`.  Indeed the only prime
  exponent below 127 in the allowed residue classes is 97, but
  `11447` is a proper divisor of `2^97-1`.
* In fact
  \[
       e\ge51{,}539{,}607{,}551,
       \qquad c>11{,}596{,}411{,}698{,}525.
  \]
* The recipient has exact order
  \[
       \operatorname{ord}_q(p)=2e,
       \qquad e\mid2^{c-1}-1.
  \]
  If `e<r`, then `e=2^s-1` is itself Mersenne prime, where
  `s` is the least positive residue of `c` modulo `z`; moreover
  `d<=s<z` and `c=s mod z`.

These local congruence conditions can be combined with the global
sole-repeated-base theorem to exclude the family completely.

## Global closure by the sole-repeated-base bound

In this family the odd component `p^e` is repeated (`e>=3`), while
the components `q` and `r` are simple.  Every odd component in the
binary group is simple by definition.  Thus `p` is the sole repeated
odd base of the putative unitary perfect number.

Write `a=v2(n)`.  If `a>=14`, the independently certified theorem in
`erdos1052-terminal-prime-bounds.md` gives `p<=2000` for every unitary
perfect number with a sole repeated odd base, with no restriction on
its repeated exponent or on the number of simple primes.  This
contradicts
\[
                  p=2^d r-1\ge3\cdot2^{33}-1>2000.
\]

If `a<14`, use the compressed supplier identity.  The binary origin's
odd repeated transfer `D_(2^a)` satisfies
\[
                  D_(2^a)\le2^a+1.
\]
No residual successor returns a factor `p`: indeed `p^e+1` has odd
part `rq`, while `q+1` and `r+1` are powers of two.  Hence all `e`
copies of the sole repeated base `p` must be supplied by the binary
group, so in fact
\[
                  p^e\mid D_(2^a)\le2^a+1.
\]
In particular `p<=2^a+1<=8193`, again contradicting
`p>=3*2^33-1`.

Therefore no unitary perfect number can realise the surviving
terminal Mersenne family.

## The Fermat-prime congruence

Let `F` be one of `5,17,257,65537`.  Its multiplicative-group order
is respectively `4,16,256,65536`, while the order of 2 is
`N=4,8,16,32`.  Once `d` is at least `2,4,8,16` respectively,
`e=-1 mod 2^d` gives
\[
                         p^e=p^{-1}\pmod F.
\]
Neither `p` nor `p+1` vanishes modulo `F`: otherwise primality would
make `p=F` or `r=F`, both incompatible with `d>=3` and the Mersenne
form of `r`.  Hence
\[
 q=\frac{p^e+1}{p+1}=p^{-1}\pmod F,
 \qquad 2^c=\frac{p+1}{p}\pmod F.                 \tag{1}
\]

Assume first `z` is odd.  Since a Mersenne-prime exponent is prime,
this is exactly the case `r>3`.  Modulo 3, `r=1`; primality of
`p=2^d r-1` therefore forces `d` odd.  Exhausting the odd residues
of `(d,z,c)` modulo `N` in (1) gives successively

* modulo 5: `(1,1,1)` or `(1,3,3)` modulo 4;
* modulo 17, after the previous restriction:
  `(1,1,1)` or `(1,7,7)` modulo 8;
* modulo 257: `(1,1,1)` or `(1,15,15)` modulo 16;
* modulo 65537: `(1,1,1)` or `(1,31,31)` modulo 32.

Each stage raises the lower bound on `d` enough to justify the next
use of the full multiplicative-group order.

## The branch `r=3`

Here `p=3*2^d-1`.  Modulo 5, equation (1) leaves
`(d,c)=(2,1)` or `(3,3)` modulo 4.  The isolated value `d=3`
has `p=23` and `e=7 mod 8`; direct enumeration modulo 257 shows that
no such exponent can make `(p^e+1)/(p+1)+1` a power of 2.

For `d>=4`, the modulo-17 table and the modulo-5 restriction force
`(d,c)=(2,5) mod 8`, hence `d>=10`.  The full exponent reduction is
then valid modulo 257, whose residue table has no admissible pair at
all for `r=3`.  Thus this branch is impossible.

## The order-64 refinement

The prime 641 has `ord_641(2)=64`.  Lift the modulo-32 candidates to
modulo 64.  When the residue of `p` has power-of-two order, its order
divides the 2-primary part 128 of `640`; since `d>=33`, the congruence
`e=-1 mod 2^d` gives `p^e=p^{-1}`; impose (1).
If the order has an odd factor, retain the residue conservatively.
Also discard `p=0 mod 641`, since `p=641` has `v2(p+1)=1`.
The six triples displayed above are exactly the survivors.

The same argument applies to both Mersenne exponents `z` and `c`.
The accompanying verifier checks all primalities, orders, tables, and
the proper factor of the exponent-97 Mersenne number.

For the last numerical bounds, write `e=k*2^d-1`.  At the minimum
possible `d=33`, the five values `1<=k<=5` are composite (the verifier
checks explicit factors), while `k=6` is prime.  If `d=33`, the
modulo-64 table forces `z=1 mod 64`, hence `z>=193`; so
`d+z-1>=225`.  If `d>33`, the same table gives `d>=65`, already making
the following lower bound much larger.  Finally
\[
 q=H_e(p)>p^{e-2},\qquad p>2^{d+z-1},
\]
and `q+1=2^c`, which yields the displayed bound on `c`.

Finally, `e` is prime and `q` divides the `2e`-th cyclotomic layer,
not `p+1`, so `ord_q(p)=2e`.  Since
`q-1=2(2^(c-1)-1)`, this gives the displayed divisibility.  Also
`q>p>r`, hence `c>z`.  Reduction of `H_e(p)=q` modulo `r`, where
`p=-1`, gives
\[
                         e=2^c-1\pmod r.            \tag{2}
\]
If `e<r`, put `s` for the nonzero residue of `c` modulo the prime
`z`.  Both sides of (2) then lie strictly between zero and `r`, so
`e=2^s-1`.  Primality makes `s` prime, while `2^d` dividing `e+1`
gives `d<=s`.
