# A shared denominator widens the interval below 1/32

Under entropy equality the draft gives

    x=1/8  implies  w≤43/1384.

This replaces the loss of 1/5000 in Neighbour106 by 1/173.
The main change is to clear the final identity only once,
retaining the common factors of the two polynomial denominators.

## Preliminary sizes

Use sixteenth units. By Double105 write w=1/2−h with
0<h<1/346, and a=1/2+h. Use Neighbour106 up to the
smaller cut, with e=2h. Those placement arguments still
apply. In particular a<0.503, so the no-short-part comparison
has 2+w−(9+a)/2>−3+a. The other signed bounds there need
only a<1 and b≤a. No coefficient estimate of that note is
used. Write k=w+ℓ and A for the first long jump product.

* For X short we have k≤1/2, u≤h, v≤2h and p*≥1−4h
  by j+2(g−1)≤2h and p*≥2k−j there.
  Here g denotes the multiplier height at X and j its
  preceding short mass. Also d₄≤1−p*−j≤2h by reserving
  f, the short prefix, X and G separately.
* For X long we have u+ℓ≤2h and d₄≤2h. If d₄>0,
  reserving the short preceding mass k before G gives
  d₄+2ℓ+u≤2h.

In both cases keep the notation of Double105:

    F=T₁ X=c+I K,      c=m T₀,      m Z₂=T₁+I J,
    J=i H,              K=B H,       P=c₀+c₁ F Z₂.

Here ht m=u, ht i=v and ht B=u+v. The positive small
constant c₀ and positive coefficient c₁ come from the
cut below four. Specifically c₁ is a small multiple of
B₄/m₄, so has height zero and denominator dividing m₄
up to small factors. All denominator statements below
allow a factor of negligible height. A rational used as a
common denominator has small denominator itself, so its
numerator suffices for clearing.

## The cut below one

The two inputs I,J have heights w,a. The output groups
are A, Z₂/A and m, of heights k, 1−u−k and u. All cross
up to negligible factors as in Neighbour106. Write W,R
for the physical departure and return, of heights 1/2+l
and 1/2+r. Then 0≤l,r≤h. The return belongs to J, and
the departure cannot belong to m. Write N₁=L I for
the complementary input, where ht L=h−r and L has small
denominator. Hence J is proportional to L R. With lower
path data m₁,i₁,B₁ of heights l,r,l+r, respectively,
and positive small defects T₂,T₃, we have

    T₃ W=m₁ T₂+B₁ L I,   m₁ R=i₁ W+B₁,
    m₁ Z₁=T₃+i₁ L I.

Thus J is affine in I with common denominator m₁ and
constant and linear coefficients of upper heights h,2h.
The polynomial for Z₂ has denominator m m₁ and coefficient
of degree n of upper height n h−u, for 0≤n≤2.

Use the representation

    G A=D₁ I+E

with D₁,E,G positive of small denominator. If W is in A
then A/W has small denominator. Use the first path formula
with G=1. The heights of D₁,E are ℓ,ℓ−h and ℓ≥h+l.
Otherwise A divides Z₁ up to small factors. Use the third
formula with G=m₁ Z₁/A, obtaining heights h,0,h−ℓ for
D₁,E,G. Here W lies in Z₂/A, giving u+l≤h−ℓ. In both
cases ht D₁−ht E=h.

## X long

Use the unnormalised reductions of Neighbour106,

    λ c²=γ K²+δ F,      γ(I K−c)+δ I² ≡ 0  modulo A,

with γ positive small, ht λ=1+2h and δ of small denominator
and upper height 2h+u. Multiply the second relation by D₁²
before reducing I. This gives

    γ D₁ E K+γ c D₁²−δ E²=A V

with V of small denominator, without dividing by the slope
of A. Indeed D₁ I≡−E modulo A. Since ht K=a+u, the first
term dominates the others by 1/2. Hence ht V equals
ht(D₁ E)+a+u−k.

Substitution of G A=D₁ I+E gives K affine in I with
denominator L₀=G D₁ E. Its constant and linear coefficients
have upper heights h+u and 2h+u since the slope has height
a+u−k+ℓ=2h+u and multiplying by E/D₁ loses h.
Thus F has coefficient bounds n h+u at degree n, and
λ has bounds n h+2h by the formula for λ c². The same
bounds for P are n h by its displayed formula above.

The denominators for λ and P divide (m L₀)² and
m L₀ m₁ m₄ respectively. Therefore a single denominator
for λ¹⁸ and P⁹ is

    (m L₀)³⁶ (m₁ m₄)⁹.

Its height is at most 117h. To see this, if W belongs to
A then ht L₀=2ℓ−h and u+ht L₀≤h+ℓ≤3h. Also d₄=0
since ℓ≥h, and l≤h. Otherwise ht L₀=2h−ℓ, u+l≤h−ℓ,
and d₄≤2h−u−2ℓ when positive. For d₄ positive we have

    4(u+2h−ℓ)+l+d₄ ≤ 10h+3u+l−6ℓ ≤ 13h.

For d₄ zero the same final bound follows immediately.

## X short

Here K=(B/i)J. Thus F again has coefficient bounds n h+u,
with denominator i m₁, and P has bounds n h with
denominator i m₁² m m₄. Write A* for the entire long
product outside f, and C=Z₂/A*. By Neighbour106,

    λ T₁²=γ J²+δ A*,     A*=Z₂/C,

where δ has small denominator and upper height 1+2h−p*.
Now ht C=1−u−p*, so λ has bounds n h+2h and denominator
m₁² m C. Moreover m₄ divides C up to small factors:
its physical payments cross below two, are distinct from
the long outputs and cannot include the short X. Thus a
single denominator for λ¹⁸ and P⁹ is

    (m₁² m C)¹⁸ i⁹.

Its height is at most 18(2l+1−p*)+9v≤126h.

## Final comparison

Since λ and D are powers of the same prime, λ¹⁸=κ D
with κ an integer of height 36h. Form the polynomial

    λ¹⁸−κ(α P⁹+β).

Write this polynomial as R(z), with z standing for I.
Its coefficient of degree n has upper height (36+n)h
before clearing, and at most (162+n)h after clearing.
The degrees of λ and P are two and four by their heights
and coefficient bounds. The multiplicity argument of
Double105 shows that R is not the zero polynomial. In
fact the same argument rules out any identity

    λ¹⁸ = c* P⁹ + d*

with both constants nonzero, by considering a root of λ.

## A low-order coefficient suffices

We claim R has order at most ten at zero. If R(0)=0,
both P(0) and λ(0) are nonzero since P(0)=c₀+c₁ c T₁/m
is positive and κ,α,β are positive. Write

    U=λ¹⁷ λ',    V=P⁸ P',    R'=18 U−9 κ α V.

If R has order m*≥2 then U' V−U V' has order at least
m*−2 by substituting for U using R'. Factoring λ¹⁶ P⁷
leaves

    W=(17 λ' P−8 P' λ) λ' P'+(λ'' P'−P'' λ') λ P.

This has degree at most eight because the degree-nine
terms cancel. If W vanishes identically, U/V
is constant, giving λ¹⁸=c* P⁹+d* by integration, with
c* nonzero. If d* is nonzero this was already excluded.
If d*=0 then R is a scalar multiple of P⁹ minus κ β.
Unless the scalar vanishes, R has order at most four at
zero by factoring the difference of ninth powers at P(0).
If the scalar vanishes R has no zero there. Thus in this
exceptional case the same order bound holds directly.
For W nonzero we get m*−2≤8, as claimed.

After clearing denominators let n be the smallest degree
with nonzero coefficient. Since I is a positive integer
and R(I)=0, division by Iⁿ shows this coefficient is
divisible by I. But its upper height is at most 172h,
strictly below w=1/2−h. This contradiction proves the
bound. Smaller short inputs and general finiteness remain
unresolved.
