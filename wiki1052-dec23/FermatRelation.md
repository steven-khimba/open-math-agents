# A fixed modulus bounds the shared exponent

Assume an infinite sequence of distinct unitary perfect numbers with
at most six canonical paths. Use [SixFermat](SixFermat.md) and its
notation. The claim below is a computer-assisted necessary condition.

Eventually **no odd full power is 1 modulo M = 2^32−1**. In particular
the exponent e=g+h on the shared binary base p lies in

    {2,4,8,…,16384}.

More generally, no full power on an ordinary path has exponent divisible by 32768.
This last restriction still permits large odd exponents.

## Three primes excluded on ordinary paths

Pass to an extracted sequence as in SixFermat. The five bounded heads
pay at most two bounded top bases, plus unseen Mersenne bases. Indeed
they pay at least two bounded bases by [MovingIndex](MovingIndex.md).
In the only case with a third bounded top, that top is paid solely by
C by [SixPeriodic](SixPeriodic.md). The seven possible unseen bases
are 7,31,127,8191,131071,524287,2147483647.

None of 17,257,65537 can occur on an ordinary path.
Consequently none divides the successor of any ordinary row.
Indeed a pure successor pays an ordinary predecessor. An ordinary
head pays only bounded tops or growing Mersenne powers on ordinary
paths. Here are details of the exclusion even for rows that are
not tops. Each of the three bases r would occur with even exponent
f since the sole odd row 2 modulo 3 is 5 or 11.

* For a nonhead, [SixSmooth](SixSmooth.md) under “One divisor of F”
  uses just the head bound and the prime power predecessor to leave
  (r,f)=(17,4),(257,32),(65537,16). The last two predecessors
  are too large to be heads and their next reverse steps fail. For
  17^4 the predecessor 41761 must be a head paying 7·19·157.
  Thus 19 and 157 use both bounded slots. The search with
  (17,19,157) and all seven unseen bases in
  [the expanded ledger](moving_sets.log) already excludes this.
* For a head, f is even with r^f<2^52. Every odd prime dividing
  r^f+1 is 1 modulo 4, so none is an unseen Mersenne prime. At
  most two prime factors are allowed, counting distinct bases.
  [SmoothPrime](SmoothPrime.md) lists the possibilities. Every
  two-base pair there is contained in one of the tested triples
  in [the expanded ledger](check_moving_sets.py). In the only
  one-base case, 17^4 pays 41761 and the exponent of 41761 must
  exceed one or 17^4 is not a head. The higher-exponent exclusion
  of SmoothPrime applies unchanged. In its head cases 41761 itself
  has already used one bounded slot and at least two further
  non-Mersenne bases are demanded.

Only absence from ordinary rows and their successors is used next.

## The reverse step

Suppose an ordinary vertex is 1 modulo M=3·5·17·257·65537.
If it is a head, record that head. Otherwise its predecessor x
is 2^j modulo M with j≡1−u modulo 32, where u is the step cost.
For j=0 continue in reverse. For 0<j<32, the prime
2^(2^ν₂(j))+1 divides x+1. The cases 17,257,65537 are excluded
above. If it is 3, then x is 5 or 11, neither a power of two
modulo M. Hence j≡2 modulo 4.

If x is a head, record it. Otherwise its predecessor is 5^f and
x+1=2^s 5^f. Modulo 17, the residues 1+2^j for j≡2 modulo 4 are
5 and −3, both nonsquares, while 2 is a square. Thus f is odd
and the unique row 2 modulo 3 forces f=1. Checking j and s modulo
32 gives only (2,0) and (30,30).

Consequently at least one of the following must occur.

1. An ordinary head is 2^j modulo M for j=0 or j≡2 modulo 4.
   Such a head is at least 2^32 since it is odd and exceeds one.
2. The row 5 is extended by 5·2^s−1 with s≡0 or 30 modulo 32.

## Finite replay

[The script](check_fermat_relation.py) uses the
[FourPureGap](FourPureGap.md) cutoff with five ordinary heads
and target 2/(1+2^(−128)). The abundance on those paths tends
to two from below. It rejects a prefix with more than two distinct
head-payment bases outside the unseen Mersenne list or any payment
to 17,257,65537.

In case 1 the cutoff before four heads are present is always
below 2^32. After four heads, alongside every pure extension,
try all allowed residue classes of the last head through the
cutoff, then only pure extensions. In case 2 prohibit head
payments to 5 and restrict its pure extension as above. Until
both bounded slots are used, try every eligible prime power.
Once both are used, generate new heads by products of the allowed
bases and powers of two, and still try every pure extension.

Run `python3 -B check_fermat_relation.py` with SymPy and assertions
enabled. [The log](fermat_relation.log) gives the finite counts.
The two searches visit 1,844,005 and 1,006,132 prefixes respectively.
Neither reaches the target.

## The exceptional path and the exponent

If any vertex above or at Y is 1 modulo M, all later vertices
are too because those steps are units. Then Z≡1, hence p^g≡2
modulo M since F≡2. If e≥32, then (p^e)^g≡1, so p^e≡1 as
every unit modulo M has power-of-two order and g is odd.
This contradicts the ordinary result. For e=2,4,8,16 use
q=2^e+1 dividing M. Modulo q, (p^e)^g≡−1 forces p^e≡−1.
Its ordinary predecessor (p^e+1)/2 cannot be divisible by
17,257,65537. For q=5 it would be a growing power of 5,
impossible by [FixedPowerArms](FixedPowerArms.md).

Finally a base coprime to M raised to a multiple of 32768
is 1 modulo 3,5,17,257 and ±1 modulo 65537. The negative
sign requires 65537 to divide the successor, impossible on
ordinary paths. Of the primes dividing M, only 3 and 5 could
occur on those paths, and 3 is simple. A power 5^f with
32768 dividing f exceeds the head bound and forces four
reverse unit steps since ν₂(5^f−1)≥17 and all four resulting
values still exceed the bound. The fourth vertex is divisible
by 5, repeating a base. This proves the claimed exponent bound.
In particular e is a power of two below 32768.

The same divisibility restriction holds for the exponent v at Z.
Indeed its base z tends to infinity. If 32768 divides v, then Z²≡1
modulo M, so (p^g)²≡4. Raising to e/2 gives exactly the same
congruence (p^e)^g≡2^e used above. Thus the same contradiction
works regardless of the sign modulo 65537. In particular if Z
has a predecessor then v≤16384, since z is not Mersenne and
[the lifting argument](FixedPowerArms.md) makes v a power of two.
