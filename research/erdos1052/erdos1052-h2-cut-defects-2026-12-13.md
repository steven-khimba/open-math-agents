# A shared modulus at adjacent cuts

Take any nonempty set L of odd rows of an even unitary perfect n.
Put s=Σ_{p in L} v₂(X_p+1)−1, F the odd product sent by L to its
complement and O the odd product received from that complement.
The [cut identity](erdos1052-h2-downhill-2026-12-13.md) gives

    (1/2) ∏_{p in L} (1+1/X_p) = 2^s F/O,    d=O−2^s F>0.

The fraction is reduced since F and O use disjoint prime bases.
Call d its defect. No ordering by size is required.

Add a single odd row X_v with cost t=v₂(X_v+1). Write G,P,f for
the new F,O,d. Then for M=max(F,G,d,f),

    t² ≤ 4t + (4s+6t) log₂ M.                                 (1)

In particular if t≥8, at least one of the four odd transfer or
defect quantities is at least 2^(t²/(8s+12t)). A cost comparable
to a forces an exponential quantity at one of its adjacent cuts
in every order where the cut before it is nonempty.

## Exact factorisation

Write B for the product paid by L to v, D for the product paid by
v to L, and W for the odd product v pays outside the enlarged set.
Then X_v+1=2^t W D and GB=FW. The odd product R paid by the
remaining complement into L is shared by the two cuts:

    O=RD,     P=R X_v/B,     R=2^t Wd−Bf.

Indeed Bf=RX_v−2^(s+t)FW=R(2^t W D−1)−2^(s+t)FW.
In particular R>0. Put A=Wd, C=Bf, both at most M² because
B divides F and W divides G. Modulo R we have

    2^t A ≡ C,     2^s F ≡ −d.

For s=kt+j, 0≤j<t, R therefore divides both positive integers

    F 2^j C^k + d A^k,      F C^(k+1) + d 2^(t−j) A^(k+1).

No modular inverse is needed. Taking the shorter binary shift gives
R ≤ 2^(1+t/2) M^(2k+3). Since 2^t ≤ R+C ≤ 2^(2+t/2) M^(2k+3),
taking logs and using k≤s/t proves (1).

## Equal adjacent states

If F=G then B=W=1: they are equal by the product equation but W
cannot contain v and B is a power of v. If also d=f, then
R=d(2^t−1) divides O, forcing d=1 since gcd(d,O)=1. Consequently

    2^t−1 divides F 2^s+1,    2^(t−1) ≤ F+1.

For the second assertion multiply the congruence by 2^j with
0≤j<t and s+j divisible by t. Then 2^t−1 divides F+2^j.

In particular a transition between two states F=d=1 has either
t=1 and X_v=2^(s+1)+1 or t=2 and X_v=(2^(s+2)+1)/3.
There can be at most three such consecutive transitions. To see
this write S=s+1. A cost-two step requires S even because 3 divides
2^(S−1)+1. It also requires S+1 not divisible by three: otherwise
9 divides 2^(S+1)+1 and X_v is divisible by 3, but 3 already
belongs to L since it divides O. Three successive cost-two steps
are impossible since S+1,S+3,S+5 cover all residues modulo three.

A cost-one step beginning at odd S requires 2^S+1 to be a power
of 3. The value S=1 cannot occur since O would be even. For S≥3,
if 3^b=2^S+1 then b is even by reduction modulo eight. The powers
of two 3^(b/2)±1 differ by two and must be 2,4, forcing S=3.
But then L has abundance 8/5, excludes base 3 (needed for the next
row), and contains at most three rows by its total cost. Its abundance
is at most (6/5)(8/7)(12/11)<8/5. Thus a cost-one step starts only
at even S and ends the run by making S odd. This proves the claim.

The exact script experiments/h2_cut_defects.py covers all 11,285
nonempty odd-subset transitions in the five example numbers. It
checks both positive multiples, the shared product identities and
(1) by integer powers. Only two transitions are between states
F=d=1. The proof leaves varying large F or d unrestricted.
