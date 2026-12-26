# A uniform bound for middle exponents of trinomials

Let S be a finite set of s nonzero algebraic numbers. Consider
any finite family

    Y_i(Z)=1−2^{b_i} Z^{u_i}+m_i 2^{c_i} Z^{n_i},

where b_i,c_i are arbitrary integers, 0<u_i<n_i are integers,
and m_i>1 is an odd integer. Suppose that for each i there is
an integer D_i≥1 such that every root α of Y_i satisfies

    α^{D_i} ∈ S.

Then the number of distinct rational numbers u_i/D_i is at most

    s exp(12^6 (2s+3)).                                             (1)

In particular this holds with a common D whenever all the Y_i
divide powers of F(Z^D) for a single nonzero polynomial F over
the algebraic numbers. Take S to be the nonzero roots of F. The
bound depends only on their number. There is no coprimality
condition on the exponents and no degree bound on the Y_i.

## Proof

Let G be the subgroup of the nonzero algebraic numbers generated
by −1, 2, S and all roots in the family. It has rank at most s+1
since every root has a positive power in S. The product of all
roots of Y_i with multiplicities is

    (−1)^{n_i}/(m_i 2^{c_i}).

Thus m_i also belongs to G. For every root α of Y_i we obtain
a solution of X+Y=1 in G×G by taking

    X=2^{b_i} α^{u_i},        Y=−m_i 2^{c_i} α^{n_i}.

The two summands are nonzero. As G×G has rank at most 2s+2,
the number of distinct solution pairs is at most
exp(12^6 (2s+3)) by [Evertse, Schlickewei and Schmidt,
Theorem 1.1, equation (1.2), p. 808](https://arxiv.org/pdf/math/0409604#page=2),
*Annals of Mathematics* 155 (2002), 807–836.

For each i choose an odd prime dividing m_i. At any extension
of its valuation to a common number field the product of the
roots has negative order. Hence some root α has negative order.
For this root put β=α^{D_i} and take X as above. The pair
(X,β) determines u_i/D_i uniquely. Indeed at any odd place v
where β has nonzero order,

    u_i/D_i = v(X)/v(β),

since 2 is a unit. Such a place exists by the choice of α.
The prime used to find the root need not be included in the
count, since any other occurrence of the same (X,β) must
satisfy this equality at the very same place. Multiplying the
bound for solution pairs by s proves (1).

## Scope

The estimate applies separately to every simultaneous finite
specialisation with algebraic coefficients. Both the set S and
the exponents may vary between specialisations as long as s
stays bounded. In particular one need not treat varying sequences
of powers of two as a rank-one group in a sequence field.

The odd divisor of m_i is essential for this statement. For
m_i=1, take Y_i=1−Z^i+Z^{2i} for 1≤i≤M and a common D equal
to six times the least common multiple of 1 through M. All roots
then have Dth power one, but the M ratios i/D are distinct.
