# Fermat seed cuts for repeated part 3^11

Assume a unitary perfect balance with repeated part 3^11 and a=2^t.
Use the known forced 5 and 11 for t≥23 and the common closed core
F={7,17,67,83,331,661}. The core spends three units of 3-charge. The
seed F_t=2^(2^t)+1 spends none. After charging 5 and 11, the remaining
ordinary 3-charge budget is six. An ordinary prime u spends v_3(u+1).

An ordinary seed root r has 2 of order 2^(t+1) modulo r. Thus
r≡1 (mod 2^(t+1)) and r≥2^(t+1)+1. For t≥94, if the seed roots
spend at least two units of 3-charge, remove at most two of those
roots spending at least two units. None has an ordinary supplier,
so the retained ordinary support is in the proved κ90 cap-four gap.
Restoring the removed roots and seed gain multiplies by at most
(1+2^(−95))²(1+2^(−2^t))<1+2^(−91), which is incompatible with abundance
2. The seed F_t is 2 modulo 3, so at least one root is 2 modulo 3.
Consequently the root 3-charge is exactly one, used by a unique bad
root r which is 2 modulo 3 and has v_3(r+1)=1.

If another ordinary 3-charge supplier u≥2^95 existed, remove its
whole unique supplier path and the bad seed root r. The union
spends at least two units even when the path includes r. Its
abundance is at most ((u+1)/(u−1))(1+1/r) by path telescoping with
a harmless overcount at r. Restoring it and the seed multiplies
by less than 1+2^(−91). The same κ90 cap-four gap contradicts
the balance. Hence every other charge supplier is below 2^95.

There are two ways to enter the cap-five reserved-child class.

1. If the bad root r has an immediate bad ordinary child s, remove
   only r. This leaves extra 3-charge at most five and makes s
   permanently unavailable as an ordinary factor because its only
   supplier was r. The bounded-supplier result above puts s below
   2^95. For a proved gap 2^(−K) in the applicable reservation mode,
   t≥max(94,K+4) makes the restoration factor
   (1+1/r)(1+2^(−2^t)) less than 1+2^(−K−1).

2. If the bad root r has exactly one ordinary child s, then
   r+1=6s since v_2(r+1)=v_3(r+1)=1. Consequently
   3s≡1 (mod 2^t) and 3(s+1)≡4 (mod 2^t), so v_2(s+1)=2.
   For t≥99, s≥2^(t+1)/6>2^95, hence s is good (1 modulo 3) by
   the bounded-supplier result. Its even 2-valuation forces an odd
   number of bad ordinary children. Select one, z, and remove both r
   and s. The remaining 3-charge budget is at most five, and z is
   bounded below 2^95 and permanently unavailable as a factor.
   For a proved gap 2^(−K) in the applicable reservation mode,
   t≥max(99,K+5) makes the restoration factor
   (1+1/r)(1+1/s)(1+2^(−2^t)) less than 1+2^(−K−1).

The κ90 reserve-5 and κ108 reserve-11 modes are already proved. Thus
the first cut is unconditional for s=5 and t≥94, or s=11 and t≥112.
The unary cut is unconditional for z=5 and t≥99, or z=11 and t≥113.
The later-reservation mode remains open at this writing. A bad root
with multiple ordinary children all good is also outside these cuts.

The cap-four certificate is prime-gap-j1-certificate.zip (SHA-256
edbe33dcb057a07e8be5ba139ee3d17ca39f81682025aab5a049fa552542bd06).
The cap-five reservation evidence is prime-gap-j0-audit-v2.zip (SHA-256
0b2ce69515df30017a0ccc3bd0eb4d4daf0f12573bf745ed2295c3f09f464c77).
