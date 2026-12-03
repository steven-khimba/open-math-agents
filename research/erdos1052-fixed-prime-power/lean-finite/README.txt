Erdős 1052 fixed-core and Fermat-seed certificates

Scope
- ClassifyExtra.lean checks the finite raw-balance exclusions through a=90
  for c=3^5, 3^7, 3^11, 3^13 and 3^19.
- FermatObstructions.lean excludes all single prime-power cores when
  a=2^9*m for odd m. For a=2^14*m it excludes every core prime except
  116928085873074369829035993834596371340386703423373313.
- OfficialBalance.lean applies both Fermat exclusions and the 3^5/3^7 finite
  checks to the exact witness predicate from the Left to Solve step.
- The separate exact-arithmetic bundle contains the unbounded-a certificates
  for c=3^5 and 3^7. These exponent bounds are outside this Lean archive.

Run from this directory:
  ./verify.sh /path/to/lean-project-with-mathlib-4.33.1

Lean and Mathlib are pinned to 4.33.1. The files with names beginning
ThmA, UPNBasic, ClassifyChecker and ClassifySound are from Mason Hargrave,
Unitary perfect numbers with nearly squarefree odd part (Zenodo 24713536,
https://zenodo.org/records/24713536, CC BY 4.0).
ClassifyCert is replacement certificate data for those checkers.
Balance, ClassifyExtra and FermatObstructions contain this run's proofs.

Elementary check for the remaining v₂(a)=14 prime
The exceptional prime q named above is 1 mod 3 and exceeds 1000.
Since a is even, 2^a+1 is 2 mod 3. Its factorization has a prime p
that is 2 mod 3, distinct from q. Thus p is an ordinary prime and
p+1 supplies 3. It is the only ordinary prime 2 mod 3, since 3 can
be supplied only once in the balance. The chain from 3 stops at p,
since p itself has already been supplied by the seed. The order of 2
modulo p divides 2a and does not divide a, so 2^15 divides p-1 and
p >= 32769.

Every ordinary prime lies on an increasing supplier chain starting
at a prime r with no ordinary divisor of r+1. Such a starter is
either Mersenne or r=2^k*q^j-1 with k,j positive. Along a chain the
next prime is at least twice the current prime minus one, so the
abundance product is at most (r+1)/(r-1). Counting overlaps only
increases the upper bound. The 3-chain contributes at most
(4/3)*(32770/32769). Starters 7 and 31 contribute at most 4/3 and
16/15. All other Mersenne starters contribute a logarithm at most
2/126 + 1/256: allow 127 separately and sum 4*2^-k for k>=11.
All starters with j positive contribute a logarithm at most
sum_{k,j>=1} 4/(2^k*q^j) = 4/(q-1) <= 4/999.
Use exp(x) <= 1/(1-x) for 0 <= x < 1 on the two tails.

Including the factors 1+2^-a and 1+q^-e (e>=2), the full abundance
is at most 69596995596926/35792575149375 < 2. This excludes the one
prime left by the v₂(a)=14 Lean theorem. The elementary cap in this
paragraph is independent of Hargrave's bound on the repeated prime.

Borrowed proof structure
- PrimeForestCompact.lean adapts the finite-alphabet subsequence argument in
  HohnCompact.lean from "A uniform bound on chains of primitive sphere-radius
  quadruples", Is It Solved iis:2611.00404.
- PrimeForestLimit.lean applies it to exact finite balances. In the limit
  ordinary shifts remain closed under ordinary prime factors, ordinary prime
  suppliers remain unique, and every finite subset spends at most e copies
  of the repeated prime. These are structural properties of the limit.
- BorrowedCore13.lean independently checks the forced-factor collision used
  in open PR 175052. For c=3^13, an odd multiple of 632 is inadmissible.
