# A reciprocal-charge obstruction for selected valuation columns

The charge of an odd component \(w\) is \(r(w)=1/(w+1)\). For a component with prime base \(p\) and exponent \(e_p\), its receiving column records the valuations \(v_p(w+1)\) over the rows that supply it. The normalized column divides these valuations by \(e_p\).

A finite collection of actual prime rows can have charge bounded away from zero at arbitrarily large heights even when their receiving columns are exactly filled and all those receivers have arbitrarily large exponents. The construction below also prescribes high dyadic phases, permits adding the receivers' actual successor rows, and makes the contribution of the selected rows to the normalized columns arbitrarily small. The balance is imposed on the specified columns. Full unitary perfect balance would also impose it on the new primes in the auxiliary successors.

## Prime rows with disjoint receiving bases

Take the primes \(x\equiv1\bmod4\) in \((X,X^2]\), and join two of these primes when the smaller divides the successor of the larger. There cannot be two such divisors of one successor, since the product of two integers exceeding \(X\) is at least \((\lfloor X\rfloor+1)^2\); take \(X\) integral, so this exceeds \(X^2+1\). Directing the edges downwards therefore gives a forest. Indeed the largest vertex of any undirected cycle would have two outgoing edges. The charge of the full interval tends to \((\log 2)/2\) by [Mertens' theorem for arithmetic progressions](https://doi.org/10.1016/0022-314X(74)90032-8), since replacing \(1/x\) by \(1/(x+1)\) changes the sum by \(O(1/X)\). Choose the heavier class of a bipartition. Its set \(S\) has charge at least \((\log 2)/4-o(1)\), and no base in \(S\) divides another selected successor.

Let \(P\) be the odd prime divisors of the selected successors, and put \(V_p=\sum_{x\in S}v_p(x+1)\) for \(p\in P\). Since \(S\cap P=\varnothing\), the exponents at the selected prime bases can remain one. For each \(p\in P\), choose \(e_p>V_p\) as large as desired. Require each exponent to be a multiple of \(2^h\), with \(h\ge1\), and of every \(q-1\) for \(q\in S\cup P\). The actual row \(p^{e_p}\) supplies no odd valuation to any of these named columns, by Fermat's little theorem for \(q\ne p\), and directly for \(q=p\).

For each \(p\in P\), add a prime \(y_p\) whose successor supplies exactly \(e_p-V_p\) units at \(p\) and nothing to the other named columns. Specifically, if \(j=e_p-V_p\), impose
\[
 y_p\equiv p^j-1\bmod p^{j+1},\qquad
 y_p\equiv1\bmod q\quad(q\in (S\cup P)\setminus\{p\}),\qquad
 y_p\equiv1\bmod4.
\]
These are coprime residue conditions on coprime moduli. The Chinese remainder theorem and [Dirichlet's theorem](https://doi.org/10.2307/1969454) give arbitrarily large prime choices. Add one such prime for each \(x\in S\), using \(j=1\) and targeted at \(x\), to fill the named simple columns exactly as well. Choose all auxiliary prime bases distinct and outside the named sets. Their total charge can be made arbitrarily small. The newly introduced odd prime factors and the incoming columns of the auxiliary prime rows need further balance, which this construction does not impose.

In particular, for every \(M,L>0\) the choices can give \(e_p>L\) and \(p^{e_p}>(x+1)^M\) whenever \(p\mid x+1\) for \(x\in S\). With \(D_{\max}=\max_{x\in S}(x+1)\), choose the \(e_p\) so that
\[
 D_{\max}\sum_{p\in P} V_p/e_p<\eta .
\]
Then each selected row satisfies
\[
 (x+1)\sum_{p\in P}m(p)\frac{v_p(x+1)}{e_p}<\eta
\]
simultaneously for all weights \(0\le m(p)\le1\). A prescribed unbounded weight causes no difficulty on the finite set \(P\), since the individual \(e_p\) may be increased. Thus the positive selected charge does not force any corresponding lower bound on the selected share of the normalized receiving columns.

## All receiving bases large, with many small nonseed factors per row

The positive lower bound can persist as the least prime in \(P\) tends to infinity. Fix \(R\ge65537\) first. Let \(\mathcal A\) be the primes congruent to \(1\bmod4\) whose successors avoid all odd primes at most \(R\). This is a fixed union of reduced residue classes modulo \(M_R=4\prod_{3\le p\le R,\ p\ \mathrm{prime}}p\). Its prime harmonic density is
\[
 \delta_R=\frac12\prod_{3\le p\le R,\ p\ \mathrm{prime}}
               \left(1-\frac1{p-1}\right)>0.
\]
Put \(K=\exp(1/\delta_R)\). As \(X\) tends to infinity with \(R\) fixed, take all complete dyadic intervals starting at \(X\) within \((X,X^K]\). The primes of \(\mathcal A\) in these intervals have charge \(1+o_R(1)\). The same interval sum with \(1/(p-1)\) in place of \(1/(p+1)\) is also \(1+o_R(1)\).

In a dyadic interval \((Y,2Y]\), orient the same successor graph downwards and separate out-neighbours \(p\le Y^{1/4}\). When \(p\) is in the candidate vertex set, \(p>X\). The condition \(p\mid x+1\) replaces each allowed class modulo \(M_R\) by one class modulo \(M_Rp\). The [Bombieri–Vinogradov theorem](https://doi.org/10.1112/S0025579300005313) bounds the sum of errors over these moduli, since \(M_R\) is fixed and \(M_Rp\le M_RY^{1/4}\). Thus the mean number of those neighbours, conditional on \(x\) in the allowed classes of the interval, is at most
\[
 \sum_{\substack{p\in\mathcal A\\X<p\le X^K}}\frac1{p-1}+o_R(1)=1+o_R(1).
\]
Here the sum can run over the entire interval \((X,X^K]\), separately from the prime harmonic estimate on its complete dyadic subintervals. Each successor has at most four distinct prime factors larger than \(Y^{1/4}\) for large \(Y\), since the product of five exceeds \(2Y+1\). Passing from counting measure to charge in a dyadic interval multiplies the small-neighbour mean by at most two. The charge-weighted average out-degree is therefore at most \(7\) for large \(X\), uniformly over these intervals with \(R\) fixed. Discarding vertices with out-degree exceeding \(16\) removes at most \(7/17\) of the charge. The remaining graph is \(17\)-colourable by processing vertices in increasing order.

At the same time one can require many factors \(p\equiv3\bmod4\) of the successor, with \(R<p\le X^{1/8}\). The number of these factors has mean
\[
 \mu=\sum_{\substack{R<p\le X^{1/8}\\p\equiv3\bmod4}}\frac1{p-1}
      =\tfrac12\log\log X+O_R(1)
\]
and variance \(O(\mu)\) in each dyadic interval of candidate primes. For the second moment, the distinct-pair conditions use moduli \(M_Rpq\le M_RX^{1/4}\), and each such modulus occurs at most twice in the ordered-pair count. Bombieri–Vinogradov makes the total errors in each moment \(o_R(1)\) after normalization by the interval count. The main terms are those of independent indicators with means \(1/(p-1)\). Chebyshev's inequality, together with the factor-of-two comparison of charge and counting measure, therefore allows us to delete charge \(o_R(1)\) while keeping at least \(\tfrac14\log\log X\) such factors at every retained vertex.

One of the \(17\) colour classes then has charge at least \(1/40\) for all sufficiently large \(X\). Use that class as \(S\) in the same padding argument. Every receiving base is above \(R\). Writing \(d=(x+1)/2\), the \(\tfrac14\log\log X\) factors all have \(p^2\le d\), and they are nonseed for even binary exponent \(a\), since an odd prime dividing \(2^a+1\) then has order for base \(2\) divisible by \(4\). Also \(x+1\le d^2\). For \(k=\lfloor\log_2 \max_{p\mid d}p\rfloor\), the factor count eventually exceeds \(\lfloor \log_{100}(k+1)/7\rfloor\), since \(k=O_R(\log X)\).

One may add an actual binary origin with \(a\equiv16\bmod32\) without supplying any of the named columns in this large-base construction. Every named prime is larger than \(65537\). For those at which the order of \(2\) is \(32d_p\) with \(d_p\) odd, one has \(d_p>1\), as order \(32\) would imply divisibility of \(2^{16}+1=65537\). Choose \(a/16\) odd and \(1\bmod d_p\) simultaneously. Taking this \(a\) large enough, the overall dyadic budget \(a+1\) can be filled exactly by adding harmless auxiliary primes congruent to \(1\bmod4\) and \(1\) modulo the named bases. Every odd row then has cost one. This adds no supply to the named columns and can add arbitrarily little charge.

The remaining unitary-perfect constraints include balance at the unnamed columns, closure under the successor prime factors there, and the full abundance equation. The construction shows why a reciprocal-charge bound using only the tall selected receivers, their normalized capacities and the prime rows that feed them needs additional information from those constraints.

## The full abundance can approach two from below

The large-base construction also admits an arbitrarily small positive
abundance deficit. Add the four simple components
\(3,5,7,13\), whose combined abundance is \(128/65\). They
supply 3 and 7 once and require one unit each at 5 and 13.
Include these four bases in the named set for the padding
construction. Every selected successor avoids these four small primes by
the definition of \(\mathcal A\).
The repeated exponents can be multiples of the added \(q-1\)
as well, and the binary origin avoids these four bases by its
phase. The two missing units at 5 and 13 are supplied by the
same auxiliary-prime construction.

The selected class has total log abundance at least its
charge \(1/40\), which exceeds \(\log(65/64)\). Since each
individual log factor is at most \(1/X\), keep a subset whose
log abundance lies strictly below \(\log(65/64)\), with gap
at most \(1/X\). For example take an initial segment just
before the threshold is first reached. An equality at that
threshold would require a product of the selected abundance
factors equal to \(65/64\). Each selected prime is larger
than 13 and divides no other selected successor, so every
nonempty selected product has an uncancelled prime in its
denominator. Hence this equality cannot occur. Also,
\[
 0\le \log(1+1/x)-\frac1{x+1}\le\frac1{x^2}.
\]
The retained selected charge therefore tends to
\(\log(65/64)>0\).

Perform the padding on this retained subset. The repeated
exponents and the padding primes can be chosen large enough
to use less than half the positive log gap to 2. Choose the
binary exponent large enough after these choices. Its
abundance contribution can be made arbitrarily small. The
additional primes needed for the dyadic budget can be taken
arbitrarily large for this fixed exponent, so they also
fit inside the gap. In the budget count use the actual
four costs \(2,1,3,1\) of the small block. All other odd
rows still have cost one.

Thus the named odd columns and the full dyadic valuation
balance hold exactly, the total abundance approaches 2 from
below, and positive selected charge persists at arbitrarily
large row sizes. The construction leaves the unnamed odd
columns open. A uniform positive abundance gap cannot follow
from the stated partial balances alone.

## An infinite system with exact odd balance and abundance two

There is a countably infinite set of odd prime powers \(p^{e_p}\),
with each base used at most once and every exponent finite, such
that every odd successor factor belongs to its support, and
\[
 e_q=\sum_{p}v_q(p^{e_p}+1)\quad(q\text{ odd}),\qquad
 \prod_p (1+p^{-e_p})=2.
\]
There is no binary origin in this system. It models what remains
if a diagonal limit retains the full odd balance and the real
abundance while the binary component escapes.

Start with the four simple powers \(3,5,7,13\), of abundance
\(128/65\). Maintain a finite set of assigned rows with fixed
exponents. At an assigned base, incoming valuation so far must
be at most its assigned exponent. Keep a queue of two types of
obligation: assign a row at an unassigned successor prime, or fill
a deficit at an assigned base. For a queued unassigned prime,
record all the valuations supplied before its assignment. For
each outstanding obligation there is only one entry in the queue.

At each stage deal with the first obligation, if there is one.

1. For an unassigned prime \(q\), choose an exponent \(e_q\)
   at least its recorded incoming valuation, divisible by every
   \(p-1\) for assigned bases \(p\), and as large as needed.
   Its actual successor \(q^{e_q}+1\) supplies nothing to any
   assigned odd base, since its residue there is 2. Add its new
   successor factors to the queue and enqueue any deficit at \(q\).
2. For a deficit \(j>0\) at an assigned base \(q\), choose a
   fresh prime \(y\equiv q^j-1\bmod q^{j+1}\) and
   \(y\equiv1\bmod p\) at every other assigned base \(p\).
   The Chinese remainder theorem and Dirichlet's theorem give
   arbitrarily large prime choices. Take \(y\) larger than
   every assigned or queued base. Its successor fills precisely
   the intended deficit among assigned columns. The prime \(y\)
   has exponent one and zero incoming valuation so far. Enqueue
   its deficit and all new odd factors of its successor.

In either case choose the new row to consume less than one
eighth of the current positive log gap to 2. Then add a finite
batch of discretionary simple rows to consume between one half
and three quarters of the remaining gap. To find the batch, take
\(R\) above every assigned or queued base. The
[fixed-\(R\) construction above](#all-receiving-bases-large-with-many-small-nonseed-factors-per-row)
gives arbitrarily large independent sets of prime rows with charge
at least \(1/40\), whose successors avoid all odd primes up to \(R\).
Their log abundance is at least their charge. The initial gap
\(\log(65/64)<1/40\) bounds all subsequent gaps, and each
individual log contribution can be made smaller than one eighth
of the current gap. Taking an initial segment of the batch that
crosses half the gap gives the desired bound. Independence ensures
that none of the batch successors supplies another batch base.
The batch avoids all previously named columns, and its own bases
were larger than every previously recorded factor. Assign those
bases exponent one, enqueue their deficits, and record their
successor factors as usual.

The gap stays positive and decreases by at least a factor of two
at each stage. The limiting real product is therefore 2.
Every outstanding obligation eventually reaches the front,
because a stage adds finitely many entries and new entries go to
the back. The construction never oversupplies an assigned base.
Consequently all incoming odd valuations are exact in the limit.

This infinite system has infinite total dyadic cost. It need not
arise as a limit of unitary perfect numbers, and it imposes no
bound on the reciprocal mass of its high-exponent bases. Real
abundance and exact odd balance alone therefore cannot rule out
the relevant infinite limits.

### Exact closure with arbitrarily large repeated bases and outgoing support

For any cutoffs \(R\ge13\) and \(L\ge1\), the infinite construction
can have every repeated base above \(R\), with one repeated origin
supplying at least \(L\) distinct repeated bases directly. Its
incoming and outgoing odd balance is exact and its real abundance
is still 2.

After the four initial simple rows, choose a prime \(p>R\) and
assign exponent \(e=2^s m\), with \(m\) odd and \(s\ge1\).
Require \(e\) to be divisible by \(u-1\) for every odd prime
\(u\le R\), choose \(m\) with at least \(L\) divisors, and take
\(e\) large enough for the new row to use less than one eighth
of the positive initial log gap. Its successor has no odd factor
at most \(R\). For each \(d\mid m\), the
[Bang–Zsigmondy theorem](https://doi.org/10.1007/BF01692444)
gives a prime of order \(2^{s+1}d\) for base \(p\). This prime
divides \(p^{2^sd}+1\), hence \(p^e+1\). The orders are distinct,
so at least \(L\) new receiving bases are queued. The construction
assigns each of these bases a repeated exponent.

For the remaining queue steps, protect all odd primes through
\(R\) in the same congruences as the previously assigned bases.
In particular the auxiliary deficit donors avoid supplying them
unless they are a named target. The discretionary simple batches
can still be found above each stage's cutoff with charge at least
\(1/40\). As before, each stage spends between one half and three
quarters of the remaining positive log gap on its discretionary
batch, so the limiting abundance is exactly 2. Fair queue processing
fills every assigned incoming column and assigns every prime in
an actual successor, including those of the wide origin.

A genuine binary seed can also be included at the outset. Choose
\(a=2^t\) large with \(t\) above the base-2 order phases at all
odd primes through \(R\) and at \(p\). Then \(2^a+1\) supplies none
of these protected bases. Queue all of its odd factors and take
\(a\) large enough to keep the initial log gap positive. The
abundance 2 now includes the binary factor. This is still a
countably infinite system with infinite total dyadic cost. It
leaves open whether a finite system can close with total dyadic
cost exactly \(a+1\).

## Two cost-one parents suffice for the named repair

The named repair can use a bounded number of parent rows even when the number of selected primes tends to infinity. Use the same selected class \(S\) of primes \(x\equiv1\bmod4\) and its disjoint set \(P\) of receiving bases. If fitting the abundance deficit of the small block, first thin \(S\) as above.

For each \(x\in S\), choose a square root of \(-1\) modulo \(x\), then choose a lift modulo \(x^2\) for which the valuation of its square plus one is exactly one. Such a lift exists because the derivative \(2r\) at any root is nonzero modulo \(x\). Combine these choices with \(r\equiv1\bmod4\) and \(r\equiv1\) modulo every \(p\in P\) and every base in the small block. The Chinese remainder theorem and Dirichlet's theorem give arbitrarily large prime \(r\). The single repeated parent \(r^2\) supplies one unit at every selected base in \(S\), supplies nothing at the other named bases, and has dyadic cost one. Include \(r\) as a named receiver with exponent two.

Now choose the repeated exponents at \(P\), also making each a multiple of \(r-1\) so the resulting rows supply nothing at \(r\). Let \(j_p>0\) be the remaining deficit at each named column that needs repair. One prime \(z\equiv1\bmod4\) suffices to fill all deficits simultaneously. For each deficit impose \(z\equiv p^{j_p}-1\bmod p^{j_p+1}\), and at all other named odd bases impose \(z\equiv1\bmod p\). Again these are compatible reduced classes at coprime moduli. The same choice can make the repair parent an actual repeated power \(z^3\). All deficit primes are different from \(3\), since the small block already supplies its column and the other receiver bases exceed \(R\). Lifting the exponent gives \(v_p(z^3+1)=v_p(z+1)=j_p\) at every deficit prime. At the other named primes the cube successor has no valuation. The cube has dyadic cost one as well.

The two actual parent rows \(r^2,z^3\) can be arbitrarily large, so their combined abundance contribution can be made smaller than any prescribed positive gap. After choosing them, add the binary origin and the harmless rows for the dyadic budget as before. Those rows supply no valuation to the named odd columns. Thus the number of parents needed to fill all named deficits is two, independent of the number of selected rows, while the named balances, arbitrary height gaps at \(P\), and arbitrarily small positive abundance deficit all hold. The incoming column of \(z\), and new odd prime factors outside the named sets, still need balance. Naming \(z\) and repairing its incoming column can be done by another such far donor. This argument gives no bound placing that repair below the largest already tracked component.
