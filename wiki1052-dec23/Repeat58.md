# One-bit control of every repeated nonseed exponent

Let `n` be unitary perfect, let `a=ν₂(n)`, and put

    Y=2^a+1,
    X_q=q^e_q,
    h(X)=oddpart(X+1),
    V=(∏_{q|Y} X_q)/Y,
    H=∏_{q∤Y, q odd} h(X_q).

No upper bound on `n`, its number of prime factors, or any exponent is
assumed in this note.

## Excess-power lemma

Let `R` be the set of odd nonseed primes with `e_q≥2`, and define

    P_R = ∏_{q in R} q^(e_q−1).

Then

    H > P_R/2.                                                   (1)

For seed primes write `f_q=ν_q(Y)` and set

    P_S = ∏_{q|Y} q^(e_q−f_q) = V.

Combining this identity with (1) gives the unrestricted bound

    VH > (P_S P_R)/2.                                           (2)

Thus bounded `VH` forces the product of **all excess seed copies** and
**all copies beyond the first at repeated nonseeds** to be bounded.
In particular, along any sequence on which `VH` is bounded, the complete
list of repeated nonseed full powers can be made constant after passing
to a subsequence. There is no escaping family of repeated nonseed bases.

## Proof

Fix an odd prime `q` and an exponent `e≥2`. If `e` is even, then

    h(q^e)=(q^e+1)/2 > q^(e−1).

Suppose `e` is odd, so `e≥3`. Factor

    h(q^e)=h(q) Q_e(q),
    Q_e(q)=(q^e+1)/(q+1)=q^(e−1)−q^(e−2)+⋯−q+1.

The remaining alternating tail after the first two terms is positive,
and hence

    Q_e(q) > (1−1/q)q^(e−1).                                    (3)

If `h(q)>1`, then `h(q)≥3`, so (3) gives

    h(q^e)>3(1−1/q)q^(e−1)≥2q^(e−1).

The only possible loss occurs when `h(q)=1`. Then `q+1=2^j` for an
integer `j≥2`, so `q=2^j−1`. For any finite set `I` of such indices,
put `J=max I`. The inverse losses in (3) satisfy

    ∏_{j in I} (1−1/(2^j−1))^(−1)
      ≤ ∏_{j=2}^J (2^j−1)/(2^j−2)
       = (2^J−1)/2^(J−1)
       < 2.                                                       (4)

The middle product telescopes because `2^j−2=2(2^(j−1)−1)`.
Multiplying the local estimates and using (4) proves (1). Notice that
primality of every `2^j−1` in the enlarged product is unnecessary.

## The 60-bit consequences

Assume only `VH≤2^60`. Since `V≥1`, also `H≤2^60`. Equations (1)
and (2) give

    P_S P_R < 2^61.                                              (5)

There are three useful finite consequences.

1. **Every repeated nonseed base is below 1,518,500,250.** For all
   `e≥2`,

       h(q^e) ≥ (q²+1)/2.

   This is immediate in the even case. In the odd case use
   `Q_e(q)≥q²−q+1≥(q²+1)/2`. Therefore

       q ≤ floor(sqrt(2^61−1)) = 1,518,500,249.

2. **Every repeated nonseed exponent is at most 39.** By (5),
   `q^(e_q−1)<2^61`. Since `q≥3`, this forces `e_q≤39`.

3. **There are at most nine repeated nonseed bases.** The minimum of
   `h(q^e)` over `e≥2` is `(q²+1)/2`. For ten distinct odd primes the
   product is minimised at the first ten odd primes, and

       ∏_{q=3,5,7,11,13,17,19,23,29,31} (q²+1)/2
         = 11,866,475,565,097,765,625
         > 2^60.

These bounds do not use `n≤8^a`. They follow from the proposed
60-bit contradiction hypothesis alone. In particular every repeated
nonseed exponent is far inside the `2^128` range of
[MersenneCharge](MersenneCharge.md) and [OddExponent](OddExponent.md).

## Coefficient consequence for the layer arguments

The star allocation in [LayerDensity](LayerDensity.md) assigns one copy
of every nonseed prime to one supplier. Its exact coefficient identity is

    ∏ u_p = V ∏_{q nonseed} (X_q/q).

Simple nonseeds contribute one to the last product, while repeated
nonseeds contribute `q^(e_q−1)`. Hence (1) immediately improves this to

    ∏ u_p < 2VH,             Σ log₂ u_p < 1+log₂(VH).             (6)

The former pointwise estimate `X_q/q≤2h(X_q)` loses one bit for every
repeated base. Equation (6) loses less than one bit over all repeated
bases together. Under `VH≤2^60`, every such coefficient product is below
`2^61`, independent of the number of rows and the size of `n`.

The same observation can sharpen prefix-capacity arguments, provided the
first copy of each repeated recipient is assigned exactly once. It does
not by itself prove `VH>2^60`: the remaining difficulty is to incorporate
that assignment into the two- and three-group prefix replays without
double-counting a recipient shared by several groups.


## Retaining the exact Mersenne loss

In fact for every repeated odd-exponent Mersenne base q=2^j−1,

    h(q^e)/q^(e−1) = (1−2^(−j))(1+q^(−e)).

An index j≥3 is odd since a composite index makes 2^j−1
composite. The product over any finite set of such indices is at
least

    (7/8)(31/32)(1−Σ_{k≥0}2^(−7−2k)) = 20615/24576 > 5/6.

Here the tail uses the elementary union bound for finite products.
For odd a, three is a seed and j=2 cannot occur. For even a it
can cost at most an additional factor 3/4. Hence

    ∏u_p < (6/5) VH  for odd a,
    ∏u_p < (8/5) VH  in general.

This sharpening uses only distinctness of the Mersenne bases.
