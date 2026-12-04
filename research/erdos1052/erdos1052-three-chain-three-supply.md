# The unique supplier to 3 in a new three-chain solution

In a full odd-primary cover by at most three increasing divisibility
chains, the only unitary perfect numbers with $v_2(N)\le19$ are
$6,60,90,87360$. Every additional solution in this class has these
properties in every such cover.

- The binary exponent $a=v_2(N)$ is even.
- The row at 3 is simple, and its immediate larger row is 5 or 11.
- Every other odd row is $1\bmod 3$. In particular every other
  prime base congruent to $2\bmod 3$ occurs to even exponent.

Here a row means the full power of one prime, and the requirement
for a link from $x$ to $y$ is $x<y$ and $x\mid y+1$.
The [exact replay](erdos1052-primary-chain-terminal-probe.py) has a
--three-supply mode for the finite searches and fraction comparisons.

## Bounding terminal supply to 3

The [terminal supply argument](erdos1052-primary-chain-terminal-supply.md)
gives the ceiling audit with one unseen copy of 3 supplied and its row
forced to be terminal. The search ends with cap $160/81$ and every row
inspected is at most 25. Its proof applies if any source known to lie
outside the inspected rows supplies a copy of 3. In particular it applies
when $a$ is odd, or when 3 is terminal and some odd row $y>25$ supplies 3.
No donor is counted twice: the one credited copy comes from the binary
component or a row above all expansion cutoffs. The cap gives $2^a\le80$,
impossible for $a\ge7$.

Thus for $a\ge7$, if the row at 3 is terminal, all of its suppliers belong
to $\{5,11,17,23\}$, with contributions $1,1,2,1$ respectively. The
binary component supplies none because $a$ is even. For each nonempty
subset of those donors, fix the row $3^e$ with $e$ equal to the exact
contribution and require all chosen donors in the sorted prefix.
Reject any row congruent to $2\bmod 3$ outside that subset. Retain all
three possible terminal bases throughout. The largest of the 15 bounds
is $36372480/18186259$, the bound for the donor set $\{5\}$, and
$2^a<2^{20}$ follows. Each audit either finishes or first exits past its
cutoff, where its tail bound applies. A sorted prefix cannot skip a
required row and later contain it.

The same replay runs the exact target $2^{a+1}/(2^a+1)$ for every
$1\le a\le19$ with the actual seed supply and no terminal condition
on 3. It returns $6,60,90,87360$. This covers all small exponents
and all covers in which 3 is terminal.

## Bounding the donor when 3 is nonterminal

If 3 is absent, every odd row is $1\bmod3$. The least possible starts
of three distinct chains are then bounded below by $7,13,19$. The
abundance is at most $(4/3)(7/6)(10/9)=140/81$ by the usual tail bound.

If $3^e$ is nonterminal, its immediate larger row is the only donor
of 3 and contributes exactly $e$. All other rows are $1\bmod3$ except
$3^e$ itself. If $e\ge3$, neither $3^e$ nor its larger donor can
lower any of the three start bounds $7,13,19$. If $e=2$, neither
3 nor 5 can occur, and 11 cannot occur either since $9$ does not divide
12. The chain starts are at least $7,9,13$, giving
$(4/3)(5/4)(7/6)=35/18$. Both bounds rule out $a\ge20$.
Hence $3$ is simple.

Let $y$ be its unique donor. The two other chains consist entirely
of rows congruent to $1\bmod3$. A multiplier on either of those
chains is $2\bmod6$, because it is even and takes a row congruent
to 1 to another such row after subtracting one.

If neither of these two chains starts at 7, their joint abundance
is at most $35/27$, by starts at least 13 and 19. If they start at
7 and 13, the 7-chain cannot use 13 as its successor and its next
row is at least 55. The 7-chain contributes at most
$(8/7)(56/54)=32/27$, and the two chains at most $112/81$.
If one starts at 7 and the other no earlier than 19, bound the
7-chain as follows.

- When 13 is skipped, the bound is again $32/27$.
- When 13 is included but 25 is skipped, the next row is at least 103,
  giving a bound $64/51$.
- When 13 and 25 are included, the next candidate 49 repeats the
  base 7. The next possible row is at least 199, giving $128/99$.

The maximum joint bound is therefore $(128/99)(10/9)=1280/891$.
The same bound covers one or both outside chains being empty.
The chain starting at 3 contributes at most
$(4/3)(y+1)/(y-1)$. If $y\ge47$, the total bound is at most
$(5120/2673)(48/46)<2/(1+2^{-20})$. Hence $y<47$ at $a\ge20$.
The odd prime powers below 47 with $v_3(y+1)=1$ are
$5,11,23,29,41$. Exact prefix audits for $23,29,41$ give abundance
bounds $1024/513,1024/513,576/289$ respectively. Here the replay
requires both 3 and the chosen donor, assigns the donor immediately
above 3, and rules out any other donor to 3. Each bound is below
the target for $a=20$, leaving only 5 and 11.

## Consequences for large seed primes

The two-reserved-terminal replay has a stronger interpretation
than a restriction on factors of the binary seed. For $a\ge69$,
any three-chain cover has at most one terminal *base* greater
than $22{,}732{,}654{,}077{,}552$. The cutoff argument uses only
the two occupied terminal slots. Even if neither base divides
the seed, no inspected row can use either one and the same cap
gives $a\le68$.

In the large Fermat branch of the [two-form reduction](erdos1052-primary-chain-terminal-supply.md#two-large-binary-suppliers-are-impossible-for-three-chains),
write $p=2^a+1$ for the Fermat prime. Since $p\equiv2\bmod3$
and $p^e>11$, the simple row at 3 and its known donor force $e$
even. Thus this branch requires a repeated terminal and at
least one additional supplier of $p$ from an odd row of size
at least $2p-1$.

The immediate smaller row under this Fermat terminal must also
have an unbounded prime base along any unbounded sequence in
this branch. Otherwise all prime factors of $p^e+1$ would lie
in a fixed finite set: 2, the other terminal bases, and the
bounded base of that smaller row, if present. Put $X=p^{e/2}$.
Then $X+i$ and $X-i$ have product $p^e+1$ and are S-units in
the Gaussian field for the places over those primes. Dividing
their difference by $2i$ gives an S-unit equation with finitely
many solutions, contradicting $X\to\infty$.
[Effective S-unit theorem](https://arxiv.org/abs/1107.5756).
