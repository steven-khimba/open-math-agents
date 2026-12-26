# A square identity excludes the range m ≤ 1.10 log₂ log₂ n

**Conditional result for review.** Let m=ω(n) include 2, let B be the
reduced denominator of σ*(n)/n and use binary logarithms. Under the
same rational abc estimate as [PrimeLedger](PrimeLedger.md), for n>1

    log n ≪ (log B + log(2m)) 2^(0.909m − 0.123ω(B)).                (1)

The constant depends only on the abc input. Keep the earlier bound
as well for large ω(B). For integral unitary abundancy, B=1 and

    L = log log n ≤ 0.909m + log log(2m) + O(1).

In particular m≤1.10L would imply 0.0001L≤log log(2.2L)+O(1).
Only finitely many such n exist. This covers the full range of the
example in [LateSupply](LateSupply.md), including m≤1.10 log₂ ν₂(n).
The margin 0.0001 is asymptotic. It gives no practical numerical
cutoff here. The argument allows arbitrarily large m/L and leaves
Erdős #1052 open.

## Starting point and margins

Use (2)–(7) of [PrimeLedger](PrimeLedger.md), including its abc
assumption, notation, four labels and weights. The only external
inequality used here is rational abc with η=10⁻⁷ and constant Z
in that note. See [the OpenAI statement](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/ABC/Effective/Main.lean#L19-L26)
and [the Alpöge–Anonymous–Claude statement, §4](https://math.uwaterloo.ca/~mrubinst/alpoge_41_statements/).
The external proofs have not been rebuilt here.

Order the full powers X=q^e increasingly. Write T=X+1, L_i/I_i
for the reduced suffix product of T/X, D=L_i−I_i, J=gcd(I,X),
A=gcd(L_i,T), K=JA and U=T/A. Primes on symbols indicate steps
forward. The basic identities and bounds are

    K I'=I T,   D X=I+K D',   D T=I+D+K D',
    b=log I+C,  f=2b−b',  p=f/b,  g=b−log rad I,  H=log X,
    d=log D,    k=log K,   d+k≤f−C+c,   b−f+k=log T,
    c=2 log(m+2),    C=10⁹(c+Z+10).

Use only rows with b≥10⁹ C in the new estimates. Write τ=10⁻⁵,
t=1−τ. All abc applications below charge the indicated error term
at full size. This works even with common factors, as explained
in PrimeLedger. The additive allowances in each new inequality
are bounded by 10ηb+10(C+Z+10) < τ b. Indeed H≤b, d+k≤f<2b,
b'≤2b, and W below has log at most b+1. We keep enough rows beyond
each transition to have D''>0.

## Stronger transitions when J>1

If J>1, abc on D X=I+K D' gives the more precise form of (6)
of PrimeLedger

    d' ≥ g−f−τ b.                                                   (2)

Also g'≥g−log J≥g+d−f. At Z, all prime factors of U divide I.
Then rad(XT)≤K rad I, so abc on X+1=T gives g≤f+τ b.

In (7) of PrimeLedger sharpen the AF alternative, including ZF, to

    t b ≤ 2f+3f'−d   or   t b ≤ 2f+2f'+f''.                        (3)

Indeed K D'T'=D X²+M with M=(D−K D')X+K K'D''.
If M vanishes, 2H≤k+f' as in PrimeLedger, sufficient for the
second alternative. Otherwise charge M in full. Since q divides K
and every prime of U' divides D'+K'D'', with R=log rad T' we get

    R ≤ k'+max(d',k'+f'')+1,
    2H ≤ k+d'+R+max(H+max(d,k+d'), k+k'+f'') + 3ηb+Z+2.

The term d from rad D was cancelled. Substituting H≥b−f+k−1,
the last maximum gives the second alternative if its second term
wins, or if the first wins with d≥k+d'. In the remaining case use
d'+R+d'≤max(3f',2f'+f'')+1 and k≤f−d. The [Lean calculation](SquareLedger.lean)
checks these linear implications after absorbing the additive errors.

## The new constraints at B

For a B followed by J'>1 use s=0. For a B followed by F use s=1.
Put W=2D X+D−K D'=D T+I. Thus b−C≤log W≤b+1. Completing the square
in the two-step identity gives

    W²=4D K D'(X'+s)+Δ,
    Δ=(D+(1−2s)K D')²−4D K K'D''.                                (4)

When Δ≠0, charge it in full in abc. Write R=log rad(X'+s).
The radical of W² costs at most log W. Since d+k≤f and
log |Δ|≤max(2f+2d',f+f'+f'')+3, we get

    t b ≤ f+d'+R+max(2f+2d',f+f'+f'')

with room for the additive 1 in the next substitution. For s=0,
d'+R≤f' because q' divides J'. For s=1, d'+R≤2f'+f''+1 as above.
This proves the alternatives used for ordinary B rows

    s=0   t b ≤ 3f+3f'      or   t b ≤ 2f+2f'+f'',
    s=1   t b ≤ 3f+4f'+f''  or   t b ≤ 2f+3f'+2f''.                (5)

## When the square has zero error

Suppose Δ=0. Since gcd(D,K D')=gcd(D,I)=1, first D divides
(K D')² and then K divides D², forcing D=K=1. Hence I=X−D',
X>I>8, f=b−log T<C, and

    W=2X+1−D'=2I+D'+1,   W²=4D'(X'+s),
    4K'D''=(1+(1−2s)D')².                                        (6)

For s=1, every prime of T' divides I' or L_{i+1}, by label F.
Both are coprime to D'. Thus T' is a square. If a²−1=X' is a
prime power, the factors a−1 and a+1 are coprime for a even,
or are both powers of two differing by two for a odd. The only
possibilities are X'=3,8. This contradicts X'>X>8.

For s=0 give this B the label E, retaining weight +1. It is
followed by J'>1, so q'|I' and gcd(D',X')=1. Consequently D'
and X' are squares. Also q'|K' implies q'|D'+1. As q' divides W,
it divides 2I. Thus rad(2I W)≤2 rad(I)√D'. Charge D'+1 in full
in abc on 2I+(D'+1)=W. This gives

    g ≤ 1.5d'+τ b,     log rad W ≤ 1+f'.                           (7)

For the second bound use rad W≤2√D' q' and q'|K'.

## The step immediately before E

Index the predecessor by 0, keeping unmarked symbols for E. By (4)
and the two-step elimination,

    W₀²=2D₀ K₀ W + D₀²+K₀²−2D₀ K₀ D',
    K₀ W=2D₀ X₀² + 2(D₀−K₀)X₀+K₀(D'−1).                         (8)

The first error cannot vanish. Coprimality would imply D₀=K₀=1,
then D'=1. Equation (6) would give X'=X², impossible for distinct
prime bases. Charge the error at full size in abc, using (7).
Its log is at most 2+max(2f₀,f₀+d'). We obtain

    t b₀ ≤ 3f₀+f'    or   t b₀ ≤ 2f₀+2f'.                         (9)

For J₀>1 use the second line of (8) instead. If the last two terms
sum to zero, X₀² divides K₀ W. The q₀ part of W has log at most
1+d'/2, since W²=4D'X' and q₀ does not divide X'. Hence
2H₀≤k₀+1+d'/2. Otherwise charge their sum in full, with log at most
2+f₀+max(H₀,d'). As q₀ divides K₀, cancelling d₀ gives

    2H₀ ≤ k₀+f'+f₀+max(H₀,d')+4ηb₀+Z+5.

Substituting H₀≥b₀−f₀+k₀−1 yields in both cases

    t b₀ ≤ 2f₀+f'    or   2t b₀ ≤ 3f₀+2f'.                       (10)

## Interpreting the finite certificate

On an interval of large b, label E as above. Within each consecutive
run of A labels alternate A,Y,A,Y,... starting at A. Keep weight 0
for Y. Track u=g/b except at Y, where u=min(g,d)/b. Thus u≤p at Y.
Equation (2) and the bounds on g' show that the next u is at least
the positive part of the following expression

    A      (u−p−τ)/(2−p)          Y     (2u−p)/(2−p)
    F,Z    (u+1−p)/(2−p)          B,E   u/2.

Indeed only A can precede Y, and at Y the next row uses g' alone.
The F,Z bound is relaxed in the code by subtracting 10⁻⁷ from its
numerator. Use (6) of PrimeLedger with this lower information on g,
the additional Z constraint g≤f+τ b, and at E use (7) with d'≤f'
and p<C/b. For pairs use the following rules.

* For a successor E use (9) or (10) as appropriate. For an ordinary
  successor B impose no pair bound. E itself requires A or Z next.
* For B followed by J'>1 or F use (5).
* For F followed by J'>1 or F use FA or FF of PrimeLedger.
* For J>1 followed by J'>1 use AA of PrimeLedger. For J>1 followed
  by F use (3), dropping the subtraction of d except at Y, where
  d≥ub. This is the special YF test in the inner loop.

A state consists of the label and the bins for p,p',u. Floor each
value multiplied by N=192 and cap at N−1. Use lower endpoint G for u
and upper endpoints P,Q,R for p,p',p'', including 1 in the last bin.
For successor u take the floor of its indicated lower bound at G,P
or allow any bin when P=1. Each fraction is increasing in u and
nonincreasing in p on the unit square.

The pair tests divide by b and use P,(2−P)Q,(2−P)(2−Q)R for
f/b,f'/b,f''/b. These expressions are tested together. To see the
rounding is safe, raise the last coordinate first. For an expression

    xP + y(2−P)Q + z(2−P)(2−Q)R,

raising R is safe by positivity. When R is capped at 1 and z>0,
the endpoint already passes since y,z≥1 and the tested threshold
is at most 2. For Q then P use affinity in each coordinate. If
an increase would lower the expression, its value at 1 still
passes, by the coefficients in the tests. This also handles actual
coordinates above 1. In the first YF alternative the threshold is
t+G≤2 and x=2,y=3. In (9) and (10) use 2(2−P)R for f'/b₀ since
the middle factor is at most 2. The same endpoint argument applies.
Single-row tests use P,(2−P)Q with the same justification.

[The checker](verify_square.cpp) forms a cost in millionths by
rounding down a lower bound for −log(1−p/2) at the lower p endpoint,
then adding 123000w−91000. The log bounds use rational power series
as in PrimeLedger. It finds a potential V in [−305000,0] with

    V(current) ≤ cost(current) + V(next)

for every allowed transition. It enumerates the allowed third bins,
checks that each set is a suffix, and minimises over both successor
coordinates and the label. The first YF alternative admits every
third bin when it holds. Invalid current states need no outgoing
test. The 64-bit polynomial tests are below 100·10⁵·192³ in absolute
value and the 32-bit array operations stay below 10⁹. Two runs
checked 42,467,328 states with [ordinary](verify_square.log) and
[alternate](verify_square_san.log) log bounds, the latter with
undefined-behaviour sanitisation.

## Summation and endpoints

Fix any s≤m. If b_s≥10⁹ C, take [r,s] to be the longest consecutive
interval ending at s with all b_i≥10⁹ C. Then b_r≤max(b₁,2·10⁹ C).
Apply the certificate to transitions i to i+1 for r≤i<s with i≤m−2.
At a terminal row use its ordinary label, with the A/Y rule, leaving
a terminal B unchanged. No outgoing test is needed there. If s=m
the one remaining step costs O(1), since b'≤2b and h'≥h−1 for
h_i=ω(I_i). Summing the potential inequality, using w_i≤h_{i+1}−h_i
and log(b'/b)=1+log(1−p/2), gives

    log(b_s/b_r) ≤ 0.909(s−r)+0.123(h_s−h_r)+O(1).

Now h_r≥ω(B)−(r−1) and h_s≤m−s+1. Consequently

    H_s ≤ b_s ≪ b₁ 2^(0.909m−0.123ω(B)−0.786(m−s)).

This bound also holds when b_s<10⁹ C, as ω(B)≤m. Sum the geometric
series to get (1).

## Scope and reproducibility

[Six Lean checks](SquareLedger.log) cover local algebra and linear
implications. The abc applications, passage to bins and global
number-theoretic argument remain written proofs. [Exact tests](check_square_rows.py)
exercise 130,956 square identities on 18,643 lists. The only three
zero errors for (4) there are small s=1 cases. Eight additional
tests prescribe a rational tail for a local E example with X=379,
X'=5⁶, D'=9. This tail need not arise from an actual integer.
[Results](square_rows.log).

    python3 check_square_rows.py
    clang++ -O3 -std=c++17 -I/opt/homebrew/include verify_square.cpp -o /tmp/check_square1052
    /tmp/check_square1052

For the second run add -DSAME_SERIES -fsanitize=undefined
-fno-sanitize-recover=all. Keep assertions enabled.
