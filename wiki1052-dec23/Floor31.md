# A persistent deficit bound gives base three

Use the notation of [Defect30](Defect30.md). For a unitary perfect
integer n let a=ν₂(n), H be the maximum binary logarithm of its
exact prime-power blocks, b the number of maximal odd chains
x ↦ 2x−1 and K=Ω(n)−2ω(n)+3. All logs below are binary.

With the same base-two Artin density input as Defect30,

    a ≤ H ≪ log(b+2) 3^b,
    log n ≪ (log(b+2))² 9^b.                                      (1)

Consequently, as H grows,

    2K ≥ Ω(2^a+1) + (log H − O(log log H))/log 3,
    K ≥ (1/(2 log 3) − o(1)) log a.

The constant in the second line is approximately 0.315465.
The chain count and telescoping identity are due to
[lania980 with OpenAI Codex, Unitary.md, Sections 1–3](https://gist.github.com/lania980/9a48976afd8a1b3933863102d2422960#file-unitary-md).
The proof uses the head bound and chain length estimate of
[Defect30](Defect30.md#chain-accounting-and-the-length-input).
The new step is to retain a congruence for the deficit over
several successive chains. If the deficit reaches its smallest
allowed value, a common factor can be cancelled exactly.

## Partial products

Order the chains by increasing head, including 2^a as a singleton.
Put B=b+1. A chain with head x and h+1 terms ends at
y=1+2^h(x−1) and has abundance ratio 2^h(x+1)/y.

For a proper prefix write its abundance ratio N/D with positive
integers, starting at N=D=1. We cancel only where specified.
Put

    g=2D−N,      s=log D,      z=log(D/g).

Since the ratio lies in [1,2), we have 1≤g≤D and 0≤z≤s.
Adding the next chain gives, before any cancellation,

    D_raw=D y,      N_raw=N 2^h(x+1),
    g_raw=2D_raw−N_raw=2D+2^h R,       R=g(x+1)−4D.                (2)

The deficit is positive until the final transition and then zero.

Every remaining ratio is below (x+1)/(x−1), so
1−2B/(x+1)≤(1−2/(x+1))^B<N/(2D). Thus log x≤z+log(4B).
Defect30 gives h≤(log x)/0.53949+O(1). Since 1/0.53949<2
we can take E=C log(B+2)≥1 with an absolute constant such that

    S=s+E,      Z=z+E,       log x≤Z,       h≤2Z,       h≤log y≤h+Z.

In fact the proof needs only h≤2 log x+O(1).

## The retained congruence

Use d=0 when there is no congruence. Otherwise keep a positive
integer d and a positive integer D₀ with

    D₀ | D,     D ≡ D₀ mod 2^d,     0<2D₀<2^d,
    g ≡ 2D₀ mod 2^d,     g>2D₀,     log D₀ ≥ d/2−E,
    d ≤ 2S/3.                                                      (3)

In this case g≥2^d. Thus in both states

    Z≤S−d,        W=S−d/2 ≥ 2S/3.

Initially d=0 and W=E. We prove that at each transition to a
proper prefix one can preserve these conditions with

    W' ≤ 3W+E+1.                                                   (4)

Always write S_raw=log D_raw+E=S+log y.

### When h>s+1

Then 2^h>2D and (2) forces R≥0. If R=0 then g_raw=2D, so
the new ratio is exactly 2(y−1)/y. Use this representation
and reset d'=0. We obtain

    W'=E+log y≤E+3Z≤E+3W.

If R>0 use the raw pair and start a fresh congruence with
D₀'=D and d'=h. Indeed y≡1 modulo 2^h and g_raw>2D.
The remaining inequalities follow from h≤2Z≤2S,
s=S−E and S_raw≥S+h. In particular 3h≤2S_raw. We have

    W'≤S+Z+h/2≤S+2Z≤3S−2d≤3W.

### When h≤s+1

First, if h<d drop the congruence and keep the raw pair.
Then

    W'≤S+Z+h≤2S≤3W.

Otherwise h≥d. If d=0 the raw pair and d'=0 suffice.
For d>0, (2) gives g_raw≡2D₀ modulo 2^d. Also D_raw is
still divisible by D₀ and congruent to it modulo 2^d since
y≡1 there. As 0<2D₀<2^d, the deficit is at least 2D₀.
If strictly larger, keep the same congruence and the raw pair.
Its size condition persists because S_raw≥S. In both raw
cases,

    W'≤S+Z+h−d/2≤2S+Z+1−d/2≤3W+1.

If g_raw=2D₀, then D₀ divides both D_raw and N_raw.
Divide both by D₀ and reset d'=0. Since log D₀≥d/2−E,

    W'≤S+Z+h−log D₀≤3W+E+1.

This proves (4). In particular losses of the congruence
either occur on a shorter transition or pay for themselves
up to the fixed additive allowance.

## Recovering the heights

Immediately before chain i, numbered from one, (4) gives
W≪E 3^(i−1). Its largest block therefore satisfies

    log y≤3Z≤3W≪E 3^(i−1).

This includes the very last chain, for which there is no need
to define the logarithm of a new deficit. It also includes all
blocks removed from later denominators by cancellation.
The sum of the block logs within the chain is at most
(1+h)log y≪(log y)². Summing the geometric estimates proves
(1). The defect conclusion follows from b+Ω(2^a+1)≤2K as in
Defect30. For the inversion one can treat b≥log H directly
and otherwise use log log(b+2)=O(log log H).

## Finite transition checks

Using E=8, the integer replay took 2≤x≤15, 0≤h≤14,
and the following initial states.

* Without a congruence, 1≤D≤64 and 1≤g≤D.
* With a congruence, 2≤d≤7, 1≤D₀≤8, 2D₀<2^d,
  D=D₀(1+u 2^d) for 1≤u≤7, and all 2D₀<g≤D
  congruent to 2D₀ modulo 2^d.

For the 655,849 transitions with positive new deficit, exact
arithmetic checked preservation of the ratio, the conditions (3)
when active, and (4) in the equivalent form

    (D')² 2^(3d) ≤ D^6 2^(6E+2+d').

The counts were 213,382 fresh congruences, 2,062 resets at R=0,
168,989 drops at h<d, 160,454 retentions, 110,895 ordinary
steps without a congruence and 67 cancellations at g_raw=2D₀.
These are synthetic checks of the transition inequalities only.
