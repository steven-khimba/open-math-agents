# Finite cutoffs for the 60-bit search

Use the notation and [finite tree](Odd55.md) for a unitary perfect
number n with a=ν₂(n) and Y=2^a+1. Write s=ω(Y), R=n/8^a.
The very same trees give the following explicit version.

* If a≥40 and **all** seed primes exceed 2^39 then
  log₂(VH)>60 and s+log₂ R>60 whenever a is even.
  In particular this covers ν₂(a)≥38.
* If a≥40 is odd, ν₃(Y)=1 and every seed except three
  exceeds 2^39, then log₂(VH)>60 and 2s+log₂ R>60.
  This covers a whose least prime factor is ≥2^38, in particular
  all odd primes a≥2^38.

Indeed the order of two at a seed is 2d where d|a and a/d is
odd. In the first application d is divisible by 2^38, and in
the second the order index d at any seed other than three
has a prime factor ≥2^38. Lifting gives the assertion at three.

## Why the same search covers a finite n

Suppose VH≤2^60. Reserve the block of three in the second
case, exactly as in the tree. Call the other seeds large.
No nonseed can pay a large seed p, since its odd output then
contributes ≥p to H and the extra copy of p contributes ≥p
to V. Even the reserved three cannot pay p. Its block X would
give X/3≥(2p−1)/3 in V separately from the copy of p.
Either would exceed the budget.

The abundance lost by leaving out the large seeds and the binary
block, measured as one minus their product of X/(X+1), is
less than 110·2^(−39). To see this, attach the simple nonseed
leaves as in Odd55. At most three large seeds are childless
since each consumes more than 37 bits of the at most 120 in
the product of root remainders. Of the rest, choose a distinct
leaf per seed. At most 60 of these have odd output above one,
and at most 39 have unit output and index ≤39. Each such seed
loses less than 2^(−39). All other chosen leaves together lose
at most Σ_{j>39}2^(−j), and their roots lose even less.
Include the binary loss ≤2^(−40) to obtain the stated bound.

At a free search node let b be the remaining integer budget,
δ=1−N/D the positive deficit, and M=floor(log₂ b)+2.
The actual code sets u=floor((M+1)/δ). The largest u in
either replay is 3,684,665,488, so

    110·2^(−39) < 1/(u+1).

If no unselected nonseed were ≤u, the total remaining nonseed
loss would be at most M/(u+1) by the geometric estimate in
Odd55, including when none remain. Adding the omitted loss
would give δ<(M+1)/(u+1), contrary to the definition of u.
So the next free choice exists and is covered. This argument
applies at every visited free node, without assuming that
the true solution has infinitely many blocks.

Forced choices are also covered since no selected block pays
a large seed. Therefore a hypothetical n would keep supplying
a valid next choice at every state on its path, impossible in
the verified finite tree. This proof uses neither compactness
nor a Mersenne table. See [replay](replay55.log).
