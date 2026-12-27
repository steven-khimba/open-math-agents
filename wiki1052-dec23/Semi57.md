# A virtual three-way split for a squarefree semiprime odd part

This note records a possible way past the two-group obstruction in
[Uniform56](Uniform56.md). It is an algebraic reduction and not yet a
proved cost bound.

Let

    a=b p q,        b=2^v,        p<q odd primes,
    z=2^b,          x=z^(-1).

The four cyclotomic factors of `2^a+1` are

    D=z+1,
    A=Phi_(2p)(z)=(z^p+1)/(z+1),
    B=Phi_(2q)(z)=(z^q+1)/(z+1),
    C=Phi_(2pq)(z)=(z+1)(z^(pq)+1)/((z^p+1)(z^q+1)).

After their leading powers of two are removed, the three large
factors have normalisations

    f_A=(1+x^p)/(1+x),
    f_B=(1+x^q)/(1+x),
    f_C=(1+x)(1+x^(pq))/((1+x^p)(1+x^q)).

Individually these differ from one at scale `x`. That is why the
ordinary three-group argument needs `b>=K+100`, even when `bp` is
large. The small factor supplies an exact cancellation. Define

    f_A^*=(1+x)f_A=1+x^p,
    f_B^*=(1+x)f_B=1+x^q,
    f_C^*=f_C/(1+x)=(1+x^(pq))/((1+x^p)(1+x^q)).                 (1)

Then

    f_A^* f_B^* f_C^*=1+x^(pq).

Thus all three virtual normalisations differ from one at scale at
most `2^(-bp)`. The two copies of `D/2^b` inserted in the first two
groups and the copy removed from the third have net product
`D/2^b`, exactly the omitted small cyclotomic factor. There is no
analytic approximation in this cancellation.

Consequently, if the prefix-spacing argument can be written for the
three equations in (1) with their common `D` ledger, the cutoff should
depend on `bp=a/q` rather than on `b`. This would extend the
three-group part of Uniform56 to the squarefree semiprime case whenever

    bp >= K+100.                                                   (2)

It would leave only `bp<K+100`, meaning that the cofactor of the
larger odd prime is absolutely bounded.

## Overlaps

The standard gcd theorem for evaluated cyclotomic polynomials shows
that distinct factors above are coprime except for primes dividing the
ratio of their indices. More explicitly, possible transfers are `p`
or `q`, and each new copy arising from lifting occurs once. A transfer
of `p` has at most 38 bits in the regime of Uniform56.

A large transfer of `q` is a genuine extra case. It can occur between
`D` and `B` when `q|D`, or between `A` and `C` when `q|A`. In the first
case `q<=D`, so it belongs naturally in the common small-factor ledger.
The second case is not controlled by the present argument. One must
either prove that the full block at the doubly occurring seed `q`
already forces enough cost, or find the analogue of the upper split
used in Uniform56. It is unsafe simply to charge this `q` to `V`,
because both incoming copies can already occur in `Y`.

## Exact remaining lemma

What remains is a coupled-prefix lemma. Partition the actual roots of
`A`, `B`, and `C` as usual, and keep the roots of `D` in a common
ledger. Insert `D/2^b` into the abundance equation of the first and
second groups and its reciprocal into the third. One must prove the
following two points without charging `log D` independently three
times.

1. Equality at a completed prefix is impossible for the coupled
   system, including cancellation of primes shared with `D`.
2. The integer-spacing denominator contains the common `D` ledger
   only once in the sum of the three capacities.
3. If `q|A`, the overlap between `A` and `C` is removed without a
   `log q` term in an individual initial capacity, or that term itself
   is converted into a lower bound for `VH`.

If `log D` is charged separately to every group, the resulting
`3b` loss can swamp the existing numerical balancing step. The exact
product identity in (1) says that this triple charge is artificial,
but the current one-group prefix proof does not expose that
cancellation. This is the precise proof gap.

The square case `m=p^2` does not have this virtual third group. Its
cyclotomic factors are only `Phi_2`, `Phi_(2p)`, and `Phi_(2p^2)`.
After the small factor is used to correct the middle factor, only two
large corrected groups remain. It needs a different idea.
