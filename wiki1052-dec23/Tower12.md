# A compulsory chain of growing primes and where it must stop

Take the bounded tight radical limit of [Rotation9](Rotation9.md)
with a=ν₂(n)→∞, log₂ rad(n)/a bounded by C. Use the same
conditional rational-point height inequalities, including abc.
Suppose 2^a+1=D₀q₀ for a prime q₀ and log D₀=o(a). This includes
the case of a with least odd prime divisor tending to infinity
and ν₂(a)≠1 by [Diffuse10](Diffuse10.md), taking the empty
minimum to be infinity. All limiting statements use the fixed
ultrafilter. Every prime of positive rate has fixed exponent.

Starting at q₀, write h_i for the largest power of two dividing
its current exponent e_i. As long as the following stopping tests
fail there is a compulsory next prime,

    q_i^h_i + 1 = 2 D_{i+1} q_{i+1},      log D_{i+1}=o(a),
    b_{i+1} = h_i b_i,                    b_i = lim log₂ q_i/a.      (1)

Here D_{i+1} is odd. Track positive rational constants

    c₀=1/D₀,    c_{i+1}=(c_i^h_i+1)/(2D_{i+1}),     c_i=A_i/B_i

in lowest terms. Both numerator and denominator are odd, and
0<c_i≤1. The stopping tests are

* h_i≤2, or
* 1<A_i<B_i and A_i^h_i+B_i^h_i=2Z^p for an odd prime p and
  positive integer Z.

The second test is a **finite** list of possible triples
(A_i,B_i,h_i) under rational abc. It cannot occur at i=0.
Consequently some reached prime has bounded 2-part of its
exponent, with an absolute bound independent of C. More precisely
the tests must trigger by i≤floor(log₄ C) since b₀=1, individual
rates are at most C, and each continuing step multiplies by at
least four. In particular there is no such tight family in which
every reachable prime has exponent divisible by one sufficiently
large fixed power of two. This conclusion needs no control on
the odd parts of the exponents. It leaves small 2-parts open.

Also B_i^h_i divides B_{i+1} by coprimality. Once a denominator
exceeds the finite exceptional bound, only the first test is
needed. For example if D₀ tends to infinity, the terminal
exponent has 2-part at most two. If the constants stay one,
the same holds by the explicit algebra below.

## A local computation on the whole chain

Suppose (1) holds through the input at i and h=h_i≥4, with all
earlier h_j≥4. Write

    F₀(X)=(X+1)/D₀,    F_{j+1}(X)=(F_j(X)^h_j+1)/(2D_{j+1}).

Thus q_j=F_j(2^a). Put d=deg F_i=∏_{j<i} h_j. We claim that
unless the second test holds, for every N≥1, b≥0,

    F_i(2^b X^N)^h+1                                                (2)

is irreducible over ℚ. This is a pointwise claim for positive
odd integer data, so also applies over the small field by
specialising a proposed factorisation.

Let ζ be primitive of order 2h, and F_i(α)=ζ. Use ν₂(2)=1.
Initially t=ν₂(ζ−1)=1/h. Inverting one step replaces t by
(1+t)/h_j. Indeed for W=F_j(α), W^h_j−1 has order 1+t by
oddness of D_{j+1} and 0<t<1. Hence W reduces to 1. In
(1+(W−1))^h_j−1 the constant-free expansion has top term
of order h_j ν₂(W−1). All terms of degrees below h_j/2 have
coefficients divisible by four and the middle coefficient has
order one, by ν₂(binomial(h_j,k))=ν₂(h_j)−ν₂(k).
For ν₂(W−1)≥2/h_j all terms have order at least two, impossible.
Below this threshold the top term uniquely minimises the order
(the terms above the middle also have even coefficients).
This proves the rule. Finally α=D₀ F₀(α)−1 retains the last
order. It is an odd numerator over hd in lowest terms, since
each update adds an even denominator to an odd numerator before
multiplying the denominator by a power of two.

Thus [ℚ(α):ℚ]≥hd by ramification, giving equality by degree,
and α/2^b is not a square there. This field contains K=ℚ(ζ)
and i=√−1, so the exceptional −4 fourth powers are excluded too.
For (2) it remains by the binomial criterion to exclude odd
prime powers of α/2^b in ℚ(α).

## Taking a norm before testing for powers

The norm to K of α/2^b equals a nonzero rational multiple of
A_i−B_i ζ, by the degree-d equation F_i(X)−ζ. If it is a
p-th power for odd prime p then the ratio of this value to any
Galois conjugate over ℚ is also a p-th power. If A_i=B_i=1,
the conjugation ζ↦ζ³ contradicts the real-integer argument of
[Packet12](Packet12.md#an-irreducibility-lemma).

Write A=A_i, B=B_i. At any odd prime ideal dividing A−Bζ
neither A nor B vanishes, and all other conjugates are units
there since the dyadic roots remain distinct. Thus the valuation
is a multiple of p and so is the odd part's exponent at every
rational prime in the norm A^h+B^h. Its 2-order is one.
This gives the stated equation. If A=1 and B>1, we need a
little more than the norm equation: the rational multiplier
in the norm may contain odd prime factors. At any odd prime
choose a prime ideal where A−Bζ is a unit. Such an ideal
exists by conjugating, and odd primes are unramified in K.
Thus the multiplier has order divisible by p at every odd
prime. Up to rational p-th powers it is a power of two.
Conjugating ζ to its inverse and removing −ζ^(-1), itself a
p-th power, now contradicts the pure-order proof of Packet12
with D=B. This establishes (2) in all claimed cases.

Finally for 1<A<B the abc bound with exponent 1.05 gives

    B^h ≤ C₀ (2ABZ)^1.05 ≤ C₁ B^(1.05(2+h/3)).

The exponent gap is at least h/8 for h≥4, so B^h is absolutely
bounded. The list is finite, without an effective enumeration
asserted here.

## Returning to the prime graph

The shift in (1) divides q_i^e_i+1 because e_i/h_i is odd.
It has at least one visible prime divisor: its distinct radical
has rate hd by marking the 2^a line at its roots and the axes
as in Packet12, and tightness excludes a wholly diffuse support.
By [Mixed9](Mixed9.md) such a divisor belongs to the initial
small-support field, since it detects the displayed polynomial
value there. As in Packet12, it and its integer cofactor then
factor (2) on a common subdivision N with b=a mod N.
Irreducibility forces the cofactor to have negligible log size.
This proves (1), including uniqueness at positive rate. All
arguments here involve only finitely many steps at a time.

## Extending the starting point to the split case and bounded odd divisibility

The same stopping rule holds if for some fixed odd M dividing a
the least odd prime divisor of a/M tends to infinity. In particular
this removes **all** conditions on the 2-part of a for the rough
case M=1. Here b₀ is 1/M or 1/(2M), so the bound on the first
stopping index becomes floor(log₄(2MC)).

Indeed 2^(a/M)+1 divides 2^a+1. If ν₂(a)≠1 use the linear
starting factor with exponent a/M. If ν₂(a)=1 write a/M=4w+2.
There are two starting factors, both usable:

    2^(4w+2)+1 = (2X²+2X+1)(2X²−2X+1),     X=2^w.

Each starting factor is prime up to a cofactor of log o(a)
under the tight hypotheses. This follows from the factor list of
[Diffuse10](Diffuse10.md#the-exact-list-of-possible-concentrated-contributions)
at s=M, or directly from the persistence of both factors in the
subdivision factorisation there, full radical and tightness.
For s=M no fixed odd prime divides a/M, hence R_s=1 in that
list. In the split case each factor gives its own initial prime
of rate 1/(2M).

Use F₀=(2X²±2X+1)/D₀ in the split case. The inverse calculation
now ends with 2α²±2α=D₀ F₀(α)−1 of order 0<t<1.
Necessarily ν₂(α)<0, and ν₂(α)=(t−1)/2. This doubles the
reduced denominator exactly, matching the extra factor two
in the degree. The norm calculation is unchanged since the
constant is identical. In both extensions the initial variable
is 2^w with w a positive fixed fraction of a up to a bounded
error (w=a/M in the linear case). Use subdivisions of this
variable as in Diffuse10. The rate in the radical calculation
is multiplied by lim w/a, giving exactly h_i b_i as required.

The cases left out by this extension include a with unbounded
powers of a fixed odd prime divisor. They also include the
absence of tightness. Even in the covered cases the stopping
test allows a simple prime immediately.

[Finite tests](check_tower12.py) check local valuations and
irreducible substitutions on sample towers. [Output](tower12.log).
