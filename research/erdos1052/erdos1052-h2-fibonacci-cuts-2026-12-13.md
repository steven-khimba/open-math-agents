# Fibonacci growth across Mersenne rows

Let n be even and unitary perfect with a=v₂(n). Below 2^a count
the odd full powers that are simple Mersenne primes by m and all
other odd full powers by b. Call simple Mersenne primes free. Write
k for the count of non-free odd powers at all sizes. With φ=(1+√5)/2 and base-two logs,

    a < (5+log(k+3)) 3^b φ^m,
    a ≤ 2 (5+log(b+4)) 3^b φ^m.

In particular with bounded b and unbounded a one needs at least log_φ a − O_k(1) such primes.
This does not give a uniform bound when both counts can increase.

## A modular lower bound

At a prefix of odd powers in increasing order put U=∏(x+1)=2^S H
with H odd, V=2∏x and d=V−U. Include only powers below 2^a.
The shortfall d/V is positive by the unitary product. If the last
power is x=2^t−1 then

    d ≥ x/(8H).

Indeed x divides V. If 2H>x the result is immediate. Otherwise
let j=S mod t. If H 2^j≤x/2 then d≥x/2 by reduction modulo x.
If H 2^j>x/2, multiply by 2^(t−j), which is less than
2H(x+1)/x ≤ 4H. The positive integer 2^(t−j)d is congruent
to −H modulo x, so is at least x/2. This proves the bound.

More generally if x=D 2^t−1 with D odd and t≥1, the same bound
holds with H replaced by A=H D^(floor(S/t)+1). In fact with
q=floor(S/t), multiply d by D^q to obtain residue −H 2^j.
In the large-residue case multiply instead by D^(q+1) 2^(t−j)
for residue −H. The respective multipliers are at most 4A.
This argument uses unreduced products and also covers repeated rows.

## The recurrence

Write z=log(y+1) for the next power y, including the binary power
as the final step. The shortfall is at most (k+3) 2^(−z).
Indeed the reciprocal product inequality bounds it by the sum of
1/(x+1) over remaining powers. The binary and non-free terms cost
at most (k+1) 2^(−z) and all remaining free terms together at most
2·2^(−z) by the geometric series, including those above 2^a.

Put B=log U, L=5+log(k+3), P=B+log H+L. At every step

    z ≤ B+L ≤ P.

For d>U this follows from shortfall greater than half. Otherwise
V≤2U and d≥1. Immediately after a free row of index t one has
the stronger inequality

    z ≤ P_before,

where P_before is taken just before that free row. Indeed H did
not change and B increased by t. For d≤U use d≥2^t/(16H)
in 2^z≤(k+3)2U/d. For d>U the earlier half bound suffices.

A free row increases P by z and a non-free row by at most 2z.
Thus starting at P₀ and taking r consecutive free rows gives
P_r ≤ F_{r+2} P₀ for Fibonacci numbers F₀=0,F₁=1. The next z
is at most F_{r+1} P₀, including r=0. If that step is non-free
the resulting potential is at most

    (F_{r+2}+2F_{r+1}) P₀ ≤ 3φ^r P₀

by the Fibonacci recurrence starting from 3 and 4. If it is the
binary step, a<z≤φ^r P₀. Starting at P=L therefore gives even
a<L 3^b φ^m where b counts non-free rows below 2^a only.

For the second bound take a≥6 (smaller cases are immediate).
Stop as soon as the next z reaches a/2 and truncate that last
z to a/2. Terms from odd powers above 2^a now contribute at
most (a+1)2^(−a)≤2^(−a/2), since the total odd cost is a+1.
Thus throughout the shortened argument use b+4 instead of k+3.
The last step need only satisfy the upper bound for z, so the
same calculation applies without requiring it to be binary.

The exact replay experiments/h2_fibonacci_cuts.py checks the
modular estimate on synthetic parameters and the local step
bounds on the five examples.
