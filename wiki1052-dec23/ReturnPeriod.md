# A period bound on the distribution of self-returns

Use natural logs. Fix an odd prime r. Write N=b log r, L=log b,
S=√(NL), λ=L/S. For distinct odd primes q dividing r^b+1 write
q+1=2z r^h=m r^h with r∤z and retain h>0. Put

    H=h log r,  u=H/S,  v=log(m)/L,  d=ord_q(r)/2.

For any fixed 0<c<1, with x₊=max(0,x), we have

    λ Σ (cu−v)₊ ≤ B+o(1),                                    (1)
    w=√(3/4),
    B = [(w−3/4)²/(2·(1−3/4)) + 1−w−log(2/(1+w))]/2
      = 0.0457809603…

This bound controls the savings integral in [SelfProfile](SelfProfile.md).
For instance if Σ H=N+o(N) on a subset then that subset has
Σ log(m/2) ≥ (1−B−o(1))S. To see this, work first with
v'=log(m/2)/L. Positive savings with v' require u≤c+o(1)
and v≤c²+o(1). Within d≥b^(1−ε), (4) of SelfProfile gives
O_c(1/λ) such points for small ε, so replacing v by v' costs
o(1) in (1). Discarded d have Σ H=o(N), hence negligible
savings since λu=H/N. Now let c increase to 1 after b→∞.

## A common modulus

We have d|b and v≥(b/d)u² by the floor inequality (3) there.
For positive savings u<c, v<c². Discard d<b^(1−ε) as above.
Those with g=b/d>G have u<1/G, and by spacing contribute
O_c(1/G²)+o(1) to (1). Fix G for now. If no eligible point
remains we are done. Otherwise put

    D=b/lcm{g : g|b, g≤G},   T=ord_D(r).

Then D divides every retained d, log D=L+O_G(1), and D is
coprime to r since q≡1 mod 2d while q≡−1 mod r. Thus

    z ≡ r^(−h) mod D,     1≤z<D,     r∤z.

This determines z at each h, and q is unique. Use the periodic
sequence R_j of least positive residues of r^j modulo D, for
all integral j. Its digits a_j=floor(r R_j/D) satisfy
rR_j=D a_j+R_{j+1}. A residue R_{−h}=z as above starts

    ℓ= floor(log(D/z)/log r) = (1−v)L/log r + O_G(1)

zero digits starting at −h. The preceding digit is nonzero
since r∤z. Thus these designated runs are disjoint, even on
a circle of length T when each residue position is used once.

## Short period T≤√b

Take all positions modulo T satisfying the z conditions and
v<c². Their run lengths sum to at most T. Put δ=T log r/S=o(1).
For a given position the possible u form a progression of
step δ restricted by u≤√v. Including all positive h on
this progression only enlarges the bound. The sum of
(cu−v)₊ over these points is at most

    δ^(−1) ∫₀^√v (u−v)₊ du + O(1).

The O(1) errors after multiplication by λ total O_c(δ)
by the lower bound on run lengths. Since λ/δ=L/(T log r),
the total is at most

    max_{0≤x≤1} x²(1−x)/(2(1+x)) + o(1) < 0.04509+o(1),

using x=√v, the run budget and the maximum at (√5−1)/2.

## Long period T>√b

First, for every fixed θ<3/4 the points with v≤θ contribute
o(1). The distinct z in this range have products z_i z_j
in at most O_r(S) residue classes modulo D, since h_i+h_j
is O_r(S). Each class has O_G(1+b^(2θ−1)) positive lifts up
to b^(2θ), each with b^o(1) ordered factorisations by the
divisor bound. Hence the number of distinct z is at most

    b^(1/4+max(0,θ−1/2)+o(1)).

Each repeats O_r(1+S/T)=b^o(1) times, proving the claim.

Next, in any fixed subinterval I of 0≤u≤1, the designated
runs for points in I occupy at most half the corresponding
digit range up to o(S) digits. To prove this let
n=ceil(log D/log r). An n-digit window determines its starting
residue since the digits specify floor(r^n R_j/D) and r^n≥D.
Each window meets O_c(1) designated runs since each has length
≫_c n and they are disjoint. Thus the pattern of covered
positions has n^O_c(1) possibilities by recording endpoints.
For fixed η>0 there are at most

    n^O_c(1) r^((1/2−η)n) (1+O_r(S/T)) = o(S)

window starts in the range with more than (1/2+η)n positions
covered: the covered digits are zero and the remaining digits
are free. Count incidences between covered digits and windows,
including a margin of 2n at each end so every designated digit
counts n times. Divide by n and let η decrease to zero. This
proves the asserted half bound. Equivalently

    λ Σ_{u∈I} (1−v) ≤ |I|/2 + o(1),

since each length has O_G(1) rounding error and only O_c(S/L)
runs occur.

On v≥θ the ratio (cu−v)₊/(1−v) is bounded by

    (u−max(θ,u²))₊/(1−max(θ,u²)),

with the continuous limiting value at 1. Apply the interval
bound on a fixed mesh then refine, and take θ up to 3/4.
This gives half the integral of (u−3/4)/(1−3/4) from 3/4
to w, plus half the integral of u/(1+u) from w to 1.
The result is B. Let G tend to infinity to finish (1).
