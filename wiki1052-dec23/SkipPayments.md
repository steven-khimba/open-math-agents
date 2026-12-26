# Removing intermediate primes from the polynomial relations

**Conditional result.** Use the hypotheses and geometric inputs of
[ReverseRelations](ReverseRelations.md), including the proposed
truncated Vojta input, log n=O(a) and concentration on a fixed
number of suppliers. The geometry is a written argument. Write
q₀ ← q₁ ← ... for its simple reverse chain, b_i for the limiting
log of the prime divided by a, e_i for its exponent and m_i for
the copies of q_{i−1} supplied by q_i. All rates b_i are positive
and summable. The rate of ν₂(q₀+1) is positive.

Keep q₀ and any infinite subsequence of later vertices. For
consecutive retained indices r<s define

    W(r,s) = m_s b_r                       if s=r+1,
             (m_s−1)b_{s−1}                if s>r+1.

If W(r,s) ≥ b_r at every gap, **every tail of the retained
subsequence contains a finite polynomial relation over ℚ using
only retained primes**. Infinitely often q_s is algebraic
over the earlier retained primes. More generally it suffices that
for arbitrarily late retained t,

    D_t = Σ_{consecutive retained r<s, r≥t} (b_r − W(r,s)) ≤ 0.

The series converges absolutely because W(r,s)≤e_s b_s and the
full heights are summable. Thus savings across several different
gaps can be combined.

There is no bound on the number of skipped vertices in a gap.
The rate comparison is made in the original sequence field, but
none of the skipped primes is used as a coefficient.

## Proof by following one independent tail

First suppose that only finitely many retained primes are algebraic
over their retained predecessors. Choose a retained t beyond them with D_t≤0.
All retained primes from t onwards are jointly independent over ℚ.
Let E=ℚ(q₀,...,q_t) include **all** earlier primes on the original
chain. Only finitely many retained primes after t can be algebraic
over E and their earlier retained predecessors. Indeed among any
first M such primes, their relative transcendence degree over E
is at least M−trdeg(E/ℚ). Fix a retained j≥t beyond all these
exceptions, and put

    K = E(retained primes from t through j).

Build a model of K by going **forwards** from q_j down to q_t
on independent lines, then along the full original chain to q₀.
Use the slack σ and local cost l of [RamificationDepth](RamificationDepth.md).
Start on the q_j-line with 0,∞ and σ+l=b_j. For consecutive
retained r<s between t and j, expose the shift q_s^e_s+1 on
the fresh s-line and adjoin the r-line with 0,∞. This adds
e_s b_s to log canonical height. The shift and new prime together
add at most

    e_s b_s + b_r − W(r,s)

to the count. In the adjacent case every copy of q_r in the
shift can be removed before adding back the one prime. In a gap
remove all but one copy of q_{s−1}, even though **that coordinate
is absent**. The elementary radical estimate only needs actual
divisibility. The local height at 2 of the new sections 0,∞ is
zero. The shift may have a positive local height at 2, but its
entire binary power can also be removed from the count up to
one bit, independently of the odd prime saving. Thus σ+l increases
by at most b_r−W(r,s). Stop with the q_t-line still having only 0,∞.

Now adjoin the original preceding primes in order, exposing the
necessary shifts as in RamificationDepth. This part allows arbitrary
algebraic steps because the next prime is always covered. Expose
q₀+1 at the end. Its positive 2-order forces l>0 on this **fixed**
model. Consequently σ≤b_j−l+D_t−D_j. No discreteness estimate is needed.

From here go **backwards** up the retained tail beyond j. By the
choice of j every new s is transcendental over the current field.
Adjoin its line with 0,∞ and the shift. The previous retained prime
q_r is already exposed. The same count estimate now gives

    σ_new ≤ σ_old + b_s − W(r,s).

At any later retained N, truncated Vojta therefore gives
0≤σ_N≤b_N−l+D_t−D_N. This is impossible since b_N and D_N
tend to zero and D_t≤0. This argument
never claims a repetition saving when exposing the shift of an
algebraic coordinate on a general model.

Infinitely many algebraic steps imply the tail assertion by
transcendence degree, as in ReverseRelations. The same argument
works if the gap condition holds only eventually, by starting
the independent part after the exceptions.

## Split primes alone

Retain q₀ and all split primes. In a nonempty gap r<s, put v=s−1.
Its unique supplier q_s pays all e_v copies. Thus

    b_r − W(r,s) = b_v − (e_v b_v − b_r).

Here e_v b_v−b_r is nonnegative by following the whole payments
along the nonsplit stretch to the final payment of at least one
copy of q_r. In particular the gap costs at most one copy of
its last prime. An adjacent pair instead contributes
−(m_s−1)b_r. If every sufficiently late gap has e_v b_v−b_r≥b_v,
or the adjacent repetitions and other savings compensate in
arbitrarily late tails, there are disjoint polynomial relations
in **split primes alone**.

Conversely, if some split tail is independent, every sufficiently
late split tail has strictly positive D_t. In particular infinitely
many gaps must satisfy

    (e_v−1)b_v < b_r ≤ e_v b_v.

This leaves a real obstruction. A nonsplit v with exponent one
always gives a positive gap cost, even when its supplier is split.
We have no proof that the total deficit is nonpositive.

## A test without concentration for the gap accounting

On any finite interval of independent retained prime bases, take
the product of their lines with 0,∞ and their own shifts. At the
first retained index t also remove its binary payment from the
count up to one bit. Summing the same savings yields

    lim ν₂(q_t^e_t+1)/a ≤ b_N + D_t − D_N.

The removed odd primes for different pairs are distinct. This test
needs only fixed exponents, the stated rates and truncated Vojta.
The full argument above allows t to pay **zero** binary weight by
using the earlier terminal and a fixed enlarged field.

## Stronger test using the entire factorisation

In fact the test can count **all** shared and repeated factors,
including coincidences between distant shifts. For a finite retained
interval [t,N] define

    U(t,N) = (∏_{retained i=t..N} q_i) (∏_{retained t<i≤N} (q_i^e_i+1)),
    A(t,N) = lim log rad_odd(U(t,N))/a − Σ_{retained t<i≤N} e_i b_i.

Here rad_odd omits 2. In particular A(t,t)=b_t. The limit A(t,∞)
as N grows exists since each increment lies between −e_N b_N
and b_N when appending the new final index N. The earlier bound
is A(t,N)≤b_N+D_t−D_N, by the distinct odd savings above.

**If some retained tail is independent, A(t,∞)>0 for every t
in that tail.** Indeed choose j as in the proof. The independent
product model down to t has σ+l≤A(t,j) directly. Its boundary
consists of the coordinate sections and precisely the displayed
shifts, whose local binary costs cancel the omitted binary powers.
After adjoining the old chain and exposing q₀+1 we have
σ≤A(t,j)−l for a fixed positive final local cost l. All odd
support in U(t,j) remains covered. On adjoining the independent
lines from j to N, the new odd count is at most the increase
in the log odd radical. The binary count costs at most one bit.
Thus 0≤σ_N≤A(t,N)−l. Pass to the limit. In particular A(t,∞)≤0
for arbitrarily late t forces disjoint relations on retained
coordinates alone.

For the split list this has a useful graph interpretation. Let
I be the retained vertices strictly after t. Let B be **all**
odd targets outside I and q_t receiving a visible edge from I.
Then

    A(t,∞) = b_t + Σ_{v∈B} b_v − Σ_{i∈I} (e_i−1)b_i.

Indeed every row in the component sends its full limiting weight
internally by ReverseDepth. For each fixed finite set of rows,
truncate to finitely many visible targets leaving arbitrarily
small total outgoing weight. The omitted radical has at most
this weight, including any diffuse remainder. Now increase the
finite set of rows by monotone convergence for both sums.
Thus a split tail with excess exponent weight covering its
initial base and all external odd target bases cannot be
independent. The external targets remain an uncontrolled term.

[Lean](SkipPayments.lean) checks five arithmetic steps
([output](SkipPayments.log)). The [integer test](check_skip_payments.py)
checks divisibility for all 218 selections containing the starting
vertex on the 54 simple odd paths of the five known examples,
including one-vertex paths ([output](skip_payments.log)).
Neither checks the geometric input or the infinite argument.
