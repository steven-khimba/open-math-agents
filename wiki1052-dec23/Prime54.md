# The two factors when the odd half is prime

Use [Gims53](Gims53.md) and its GIMPS table input. Write
a=ν₂(n)=2m with m an odd prime. For all sufficiently large a,

    s + log(n/8^a) ≥ log(VH) > 51.

Thus if n≤8^a we need at least 52 distinct primes dividing
2^a+1. Along with [FourCost54](FourCost54.md) this gives
the 52 bound for **all** sufficiently large twice-odd a.

Suppose log(VH)≤51 along a sequence. Work with the two
stabilised groups from Gims53. Only five can be a fixed seed,
since every other seed has order 4m. The full block X of five
is fixed after passage to a subsequence since ν₅(Y)=1 eventually
and V is bounded. All other seeds have no extra copies beyond Y,
since their bases diverge. Thus J=X/5 on the side containing
five and J=1 on the other. Remove the reciprocal abundance X/(X+1)
from the limiting product on its side, retaining all leaves.

We now have on each side an infinite product over fixed leaves
only. Its limit P∞ is J/(2^t U) on the side without five and
(X+1)/(5·2^t U) on the other. In particular with χ equal to one
on the side of five and zero elsewhere,

    B = 5^χ 2^max(t,0) U     makes B P∞ integral.

Assume at most twelve fixed exceptional leaves between the two
sides. Order each list by z=log(q+1), writing q+1=D2^j. For
prefix product P of q/(q+1) write S for the prefix sum of j.
The integer N=2^S B(P−P∞) is positive since all remaining
factors are less than one, and the prefix D product divides U.
With z the next value, put b=log B+log 14. The ordinary tail
costs at most 2·2^(−z) and the exceptional tail at most
12·2^(−z), so

    N ≤ 2^(S+b−z),    z≤S+b.

Writing N' for the updated integer, we have

    D N' + N = D 2^j N − 2^S B P∞.

The positive left side is divisible by 2^min(j,S), hence at
least 2^(z−b) since log D≤log B. Applying the upper bound also
to N' proves

    min(2z,z_next) ≤ S+2b+1.

## Capacity with one step of memory

Let x=2b+1 plus the sum of previous z values. Initially y=x.
An index z must satisfy z≤y. Update x'=x+z, and put y'=x
if z>x/2, or y'=x' otherwise, valid by the preceding inequality.
Before any step δ=x−y≤z since the sizes increase. Track
c=(3x+y)/4=x−δ/4≥z. Always c'≤c+5z/4. When z≤x/2 we have
c≥7x/8 and c'≤12c/7. Otherwise c'=x+3z/4 and
x≤(4c−z)/3 since z≤y, giving c'≤4c/3+5z/12.
Thus an exceptional step costs at most a factor 7/4. At
ordinary index i the upper update is

    g(c,i)=min(c+5i/4, max(12c/7,4c/3+5i/12)).

It is increasing in c, and g(c,i)/c is nondecreasing in i/c.
Consequently surplus exceptional steps can be postponed until
needed, since g(αc,i)≤α g(c,i) for α≥1. This applies to
the real upper bounds before rounding.

The sum of the two log B values is ≤2·51+2+log 5 since
t≤1+log J and the combined UJ product is ≤(VH)².
Thus even rounding both starting c values up gives sum ≤300.
[Integer calculation](prime54.py) allows every positive
integer capacity pair of sum 300 up to exchange. It uses
the [Gims53 dominance rule](Gims53.md), rounding updates
upwards. Postponement is applied first to the real trajectory.
Thereafter the rounded trajectory may need fewer doublings
at an index. Unused doublings may again be carried forward
by the same monotonicity on the real update starting from
the rounded capacity. Both lists must eventually reach capacity
20,996,011. The [calculation](prime54.log) excludes doing so
with twelve exceptional steps in total.

There are therefore at least thirteen exceptional leaves.
The [payment bound](FourCost54.md#charging-the-selected-exceptional-leaves)
for thirteen yields VH>2^51, a contradiction. This written
argument is subject to review and gives no effective cutoff.
