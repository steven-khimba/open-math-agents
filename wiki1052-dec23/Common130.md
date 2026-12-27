# Excluding a four-unit common jump beyond the five-sixths boundary

Assume the entropy-equality setup of Binary129 with a long row of
height 8−e in sixteenth units, **1<e<3/2**. Then every common
multiplier jump is strictly below four. This includes the splitter
multiplier. In particular a leg must carry a jump of at least four
even when the product comparison in Four128 is inconclusive.

This is a draft placement lemma. It does not exclude every leg
placement at e=4/3 or establish finiteness.

## Inputs and common output

Suppose there is a common jump f≥4. By the individual bound from
Conic118, 4w+2q≥4. The physical return y below two must belong
to one of p,s,w,q as in Near124. If w<1 then some other group
reaches one, so w≤e−1 and 4w+2q≤2e+2w<4. Hence y divides I
and ht y=1+v with v≥0.

Write d for the total common multiplier height and a,m for the two
leg multiplier products. Use the full product comparison of Spread76.
The denominator exponent of the product difference is at most
8−d+2e+p and its accuracy is at least x−s=8−e+p. Strict positivity
of the difference therefore gives

    4≤d≤3e<9/2.

In particular only one common jump reaches four. Let C be the actual
common multiplier product strictly after this jump in forward order,
of height c≤d−4. Write K₀ for the reverse sum K/M restricted to
the rows strictly after that jump, including the splitter if present.
Thus C K₀ is an integer and

    0≤K₀≤K/M,    ht(K/M−K₀)≤q−4.

Indeed every omitted offset term has the f multiplier in its
denominator and at most Q in extra factors. This estimate allows
K₀=0. The notation C is local to this note.

## Keep the leading correction of the full transfer

Use Y,Ybar,Z,H,t,δ of Spread117 and Transfer120. Define

    D=a m P₀ [(H−t²Y)Z−t(K+T Y)].

This is an integer by the full-long cancellation in Transfer120.
With X=r/P one has H−t²Y=Q I²(K+T Ybar)/X and
Z=(t r−I T)/(I M a m). Substitution gives exactly

    D=P₀ [t T δ a m/P − (K+T Ybar)/M (t²+T P Q I²/r)].       (1)

The first term including P₀ is positive of height e−d. In fact
ht δ=s by the first offset term, and ht(a m)=8−d.
Since P Q I²/r differs from t/Z by a quantity of upper height
−8, the second term can be replaced to higher accuracy. More
precisely,

    D + P₀ K₀(t²+t T/Z) > 0,     of height e−d.              (2)

The replacement errors have upper heights p−8, p−d and p+q−4.
All are strictly below e−d. For the last use d−4<1/2<w+s.
The reciprocal estimate follows directly by subtracting
P Q I²/r from t I(t+P Q I)/(t r−I T). Also ht Z=ht Ybar=0.
As e−d<0, (2) rules out K₀=0 by integrality. Thus K₀>0.

## Stop the short series just before two

Form integers

    A=C(−D−P₀ t² K₀),     B=C P₀ t T K₀.

By (2), A Z−B is strictly negative of height c+e−d.
Both A and B have upper height c+p. If A≤0 then this negative
number has magnitude at least B≥1, impossible. Hence A>0.

Truncate Z just before the first reverse short jump g≥2, or keep
it in full if absent. Denote the retained sum by Z₀=S₀/(m₀ I)
and ht m₀=u. Every retained multiplier jump is below two, so
u≤2, and the substantial payments in m₀ cross below two. The
short row taking y lies on the ascent and is retained because
every substantial multiplier drop is on the descent. We have

    R=A S₀−B m₀ I < 0.

The full error contribution has height c+e−d+u+w≤e−4+u+w.
If there is a short truncation, its contribution has upper height
c+p+w−g≤4e−6<0 by the reverse tail estimate. Since R is a
nonzero integer this implies

    u≥4−e−w,    ht R≤e−4+u+w.

## Use the output below two

Let O₂ be the entire physical output from the core below two.
As y enters that core, O₂≡T₂ modulo y. Match the retained short
payments against O₂ as in Sign127. Write O₂/m₀=n/b with n,b
positive of heights 2−u and zero respectively. Let m₁,S₁ be the
multiplier and offset from the y row to the end of the short leg,
so ht m₁=0 and ht S₁≤w−1−v. Then m₁ S₀≡m₀ S₁ modulo y and

    n m₁ R ≡ b A T₂ S₁    (mod y).

The left side is negative with upper height e+w−2≤2e−2<1.
The right side is positive with upper height c+p+w−1−v≤4e−5<1.
The modulus has height at least one. This is impossible.

Finally, if neither leg has a jump reaching four then all three
lists consist of jumps below four, contradicting their combined
mass eight and the cut below four. Thus a leg jump is necessary.

The [checks](common130.log) verify (1), the reciprocal subtraction
and the linear inequalities. They assume the entropy and cut
framework. Run `uv run --with sympy --with z3-solver python check_common130.py`.
