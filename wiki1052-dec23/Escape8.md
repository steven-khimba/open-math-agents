# External radical for a finite collection with arbitrary exponents

**Conditional on the torus input of [Mixed8](Mixed8.md).** The
bound (16) there extends to arbitrary positive exponents, with
constants depending only on the number of rows. This step uses
the bounded-exponent result and its positive-root argument.

Let V be any finite list of powers X_u=u^e_u of distinct primes.
There are **no internal copy bounds**. In particular this covers
the binary column of a unitary perfect number, whose incoming
multiplicity is a+1, exceeding the exponent a.

The binary prime is allowed. Set H_u=log₂ X_u. For every fixed
k there are δ_k>0 and C_k such that, if |V|≤k and at least one
exponent is at least two,

    Σ_{q prime outside V dividing some X_u+1} log₂ q
         ≥ δ_k max_{u∈V : e_u≥2} H_u − C_k.                        (1)

No relation between the heights is needed. No assumption of
unitary perfection is needed.
In particular one can retain the binary row and any fixed
number of odd rows of a unitary perfect n. They must send
distinct prime support outside of log size at least a fixed
positive fraction of a=ν₂(n) for sufficiently large a.

## Removing the copy bounds

In the bounded-exponent proof of [Mixed8 (16)](Mixed8.md#a-finite-group-cannot-absorb-the-radical-of-a-repeated-row)
retain exactly the same rows and fix all multiplicities. This is
possible without column bounds since m_ij log p_j ≤ log(x_i+1)
and the retained logs are comparable. In (17) omit the column
sum inequality. Already the height equation h=Ph+b, h>0, b≥0,
implies spectral radius at most one by conjugating by diag(h).

If the radius is one there is a nonzero nonnegative left
eigenvector w for one. It can be taken integral. Indeed restrict
to its support and approximate inside the resulting rational
linear subspace by rational vectors positive there, then clear
denominators. Multiplying the integer identities (17) gives

    ∏_i (1+1/x_i)^w_i = ∏_i d_i^w_i.

The right side is an integer and the left side tends strictly
from above to one, an impossibility. Thus the radius is below
one. The differential and first-zero proof of (16) now works
unchanged. In particular deleting a vertex with no incoming
edges leaves all remaining equations intact. This proof uses
no bound on how many rows may pay the same prime.

## Removing the cap

Otherwise take a sequence with T the maximum repeated height
tending to infinity and with external cost o(T). Label all
rows on the bounded list and pass to an ultralimit fixing each
exponent or making it diverge. Retain the indices I for which
log u/T has positive finite limit. Every such exponent is
fixed, since repeated heights are at most T. This list consists
of odd primes. All other bases either cost o(T) in total or
grow too fast to divide any retained shift. Thus the external
radical for I still costs o(T) on this scale. The strengthened bounded
case just proved
forces every member of I to be simple.

Choose a row x attaining T, fixed as a label on the ultralimit.
It cannot be in I and hence X_x belongs to the group U of
rational sequences with numerator and denominator log radical
o(T) and height O(T). Its exponent diverges. On I we have

    u+1 = d_u ∏_{v∈I} v^{ν_v(u+1)},

with positive integer d_u in U. The multiplicities are bounded
by height comparison and can be fixed. The remaining factors
have negligible log radical. All edges on I decrease strictly in
prime size, so the identities express the primes as Laurent
polynomials over the small field in a common multiplicative
basis of U for the finite data. The same applies to the equality

    X_x+1 = d_x ∏_{v∈I} v^{ν_v(X_x+1)},

where d_x is in U by the same external support argument. Use
[PrefixTorus](PrefixTorus.md) for algebraic independence modulo
small coefficients, so these are Laurent identities.

Scale each positive unit by t to the power of its real rate
as in [SpineFields](SpineFields.md), with 0<t≤1. At all
sufficiently good specialisations every prime in I has a zero
strictly between 0 and 1. At a leaf the multiplier has positive
rate. At the zero of any child the parent equals −1, and its
value at 1 is positive. But X_x scales as X_x(1)t, so the
left side of the last equality is strictly positive. There can
be no such child. This includes the case I is empty. The
identity then reads X_x(1)t+1=d_x(1)t since the two units have
rate one. This is impossible. The proof of (1) is complete.

## A local cut and a global tail

For any repeated row x in a unitary perfect number and any k
exceptional primes S, begin at x and follow payments only into
S, to arbitrary depth. Let W be the visited set including x.
Every payment from W outside W goes outside S. Hence even
counting distinct primes just once, those exits cost at least

    δ_{k+1} H_x − C_{k+1}.

Each exit has a witnessing path of length at most k+1. The
conclusion survives deletion of *any* set of primes of total
log weight below that bound, in the sense that at least one
exit remains reachable if the deleted primes are outside W.

For n with a≥2 put M=max X_u. Unless M is repeated it is an
odd prime and divides some other X_v+1. Maximality forces
X_v=M−1, necessarily the binary power. Hence a repeated row
has height at least log₂ M−1. Taking S to consist of the k
largest prime bases shows that after discarding them the
remaining log radical is still at least

    δ_{k+1} log₂ M − O_k(1).

In fact **one row** in W pays outside S a distinct log radical
of at least this size divided by k+1. Thus it is not enough
to distribute the required tail among arbitrarily many tiny
suppliers. The constants may deteriorate with k.

## A consequence for entire growing lists

For any finite list V as in (1), of unrestricted size, let B_k
be the sum of log bases outside its largest k bases and E its
external log radical. Take the k largest bases together with
a row attaining the maximum repeated height T. Their external
primes lie either outside V or among the omitted bases. Thus

    E + B_k ≥ δ_{k+1} T − C_{k+1}.

The same applies if all omitted rows have completely unknown
shifts, using only the observed exits from the selected rows.
This does not rule out a diffuse tail of total weight comparable
to T. Nor does it give a uniform δ as k grows.

[Exact checks](check_escape8.py) and [output](escape8.log)
illustrate why the binary budget needs care and check support
accounting on five examples. They do not test the asymptotic
constants or certify the torus input.
