# The exceptional offset parameter must vanish

Under [Top64](Top64.md) alternative (7), write w=u−1/2.
We first reduce to w=0 or w=2^(−j) for an integer j≥3,
then exclude the positive dyadic endpoints. Thus w=0.

The proof uses the quadratic identity in [Norm65](Norm65.md).
In particular no direct attachment assumption for a third layer
is needed here. Heights mean log₂ divided by H.

## Jumps on the two legs

Write F=R/P, G=S/I as in Norm65. Both are positive series:
if the successive extra products on a leg are U_i and its
multipliers are a_i, its series is

    Σ_i (∏_{h<i} a_h)/(∏_{h≤i} U_h).

Both legs have negligible total multiplier height. Each positive
limiting height of U_i is called a jump. Pass to ranked limits
and extract relative orders on both legs. The two lists have
total masses 2w and w, since vanishing jumps have vanishing
total by the small-input bound. For every dyadic t≤1/4,

    the combined mass of entries strictly below t is at most t.   (1)

Indeed take a finite selection of such entries, and a good cut
just below t above their limiting sizes. Each substantial
constituent payment fills its source, since its target has height
at least 1/2 and it cannot fill the target. Thus these payments
cross that cut. The small-input estimate handles the rest.
Take increasing finite selections. This argument also applies
to extra inputs into the common segment of the configuration.

Truncation immediately before a jump of size f with preceding
mass p gives a fraction F_0=A/D of height p in its denominator
and positive error F−F_0 of height −p−f. Here D is the whole
prefix product. The error follows from its first term and the
negligible numerator heights. The denominator remains of height
p in lowest terms, since A+D y equals the product of the
preceding multipliers times the next incoming payment. The
latter payment is at a different prime from every earlier
row. Thus gcd(A,D) divides the preceding multiplier product.
The same applies to G_0=B/J before a jump of size g with
preceding mass b. Both prefixes are nonempty since the first
row on each leg receives a downward payment filling it. Their
numerators and denominators are odd.

## Locating two jumps

Suppose t<w<2t with t dyadic, hence t≤1/8. By (1) the long
leg has a jump f≥2t and the short leg a jump g≥t. Both are
unique on their respective legs at those thresholds by the
mass totals. There is no other long-leg jump ≥t. Indeed it
would be below 2t and would exhaust the allowance 2t together
with g, forcing both to equal t and leaving no room for the
remaining positive short-leg mass w−t. Consequently

    p+b≤t,   b<t,   g<2t,   f≥2t.                            (2)

Use F=φ(G) where φ(v)=K v/(v²+c v+c²), with c=m T/T'
and K as in Norm65. If g>p+b then

    p+f>p+2b,       b+g>p+2b.

Since φ has derivative at most 2^o(H) on these positive
arguments, |F_0−φ(G_0)| is exponentially smaller than
2^{−(p+2b)H}. The denominator product bound forces equality.
In this case p=2b: substituting the reduced numerator and
denominator of G_0 into φ gives a quadratic denominator of
height 2b, with cancellation of height o(1) only. Indeed for
coprime n,q the norm n²+c n q+c² q² after clearing c has
gcd with n q bounded by the squared numerator and denominator
of c. The rational factor K costs only o(1).

But c has even numerator and odd denominator, so c≠G_0 and
|c−G_0|≥2^{−bH−o(H)}. As G−G_0 has height −b−g,

    |c²−G G_0| ≥ 2^{−bH−o(H)}.

The exact difference of the two φ values is K times
(G−G_0)(c²−G G_0) divided by the product of their two
quadratic denominators. Hence p+f≤2b+g, impossible since
p=2b and f>g. We conclude that g=t and p+b=t.

All remaining jumps are smaller than t and their combined
allowance t is now exhausted before these two jumps. Thus

    b=w−t,     p=2t−w,     p+f=2w,    0<p<t.                  (3)

## The final jump gives incompatible divisibilities

Define a binary quadratic form by clearing the small denominators:

    Ψ(n,q)=h [ A(n²+c n q+c² q²) − K D n q ],

where h is a positive integer of height o(1) making all
coefficients integral. Since G=S/I, its value Ψ(S,I) equals

    h D (S²+c S I+c² I²)(F_0−F).

This is nonzero and of height p+o(1), by (3). Write I=J M,
where M contains the short-leg jump g and everything after it.
Then M has height t, and S=B M+δ with positive integer δ
of height o(1), by expanding the terms from the jump onward.
Consequently

    Ψ(S,I) ≡ h A δ²   (mod M).

Both sides have absolute size at most 2^((p+o(1))H), strictly
below M on the exponential scale. They must be equal. But the
left side is negative since F_0<F, and the right side is
positive. This contradiction proves the assertion.

## The dyadic endpoints are also impossible

Suppose w=t>0 is dyadic. Then t≤1/8. All the short-leg mass
t lies strictly below 2t. By (1) at 2t the long leg must have
an entry at least 2t, hence a single jump of size 2t. For this
jump p=0. Form the same Ψ with its preceding prefix. The value
Ψ(S,I) is strictly negative of height zero since F−F_0 has
height −2t.

By (1) at t/2 choose a short-leg jump g≥t/2. With preceding
mass b and remaining mass e=t−b−g, write I=JM and S=BM+δ
as before. Now M has height g+e and δ has height e, by the
positive series expansion. The congruence and opposite signs
force 2e≥g+e. Thus e≥g, which gives g=e=t/2 and b=0.
It follows by rational separation as above that F_0=φ(G_0):
both fractions have subexponential height and their difference
is exponentially small. Since c≠G_0, the difference formula
then gives F−F_0 of height −t/2, contradicting height −2t.

Therefore **w=0 is necessary**. In the exceptional case the two
legs have negligible total extra inputs as well as negligible
side multipliers. The two terminal payments have normalised
logs 1 and 1/2, and all substantial remaining inputs land on
the common segment. This leaves the zero case and the ordinary
placement inequality (6) of Top64 open.
