# Away-from-dyadic obstruction for transfer-budget inequalities

There are arbitrarily large binary exponents with an exact legitimate binary simple forest, dominant transfer having mantissa bounded away from 1 and 2, and an abstract residual ledger satisfying the dyadic, packet, repayment and source-cut budget conditions simultaneously. The ledger is an obstruction to proving finiteness from these conditions alone. It does not impose the individual residual successor equations.

## Exact binary part with one indirect packet

Take \(a=6+60t\) for any integer \(t\ge0\), and set \(M=2^a+1\). Since \(a=2m\) with \(m=3+30t\) odd and prime to 5, lifting gives \(v_5(M)=1\). Take the sole binary simple row to be \(5\) and its full successor \(6=2\cdot3\), where 3 is repeated. Every other seed prime is designated repeated and paid directly. The resulting exact binary ledger has
\[
  C_{\rm bin}=1,\qquad D=3M/5,\qquad
  \lfloor\log_2D\rfloor=a-1,\qquad
  D/2^{a-1}=\frac65(1+2^{-a}).
\]
The support of \(D\) includes 3 and 13, since \(a\equiv6\bmod12\) and \(2^6\equiv-1\bmod13\). The binary simple forest has one indirect packet, \(M_1=3\), with dyadic cost one. All packet inequalities therefore hold, including with the exact selected divisor \(D_*=3\).

## Constructing the residual ledger

Let \(S=\operatorname{supp}D\), \(s=|S|\ge2\), and \(\tau_q=v_q(D)\). The residual dyadic cost required by the binary identity is
\[
 K=1+\lfloor\log_2D\rfloor=a.
\]
Write \(\Delta=K-\log_2D\in(0,1)\). Use a bidirectional star on \(S\) centred at 3. For each leaf \(q\ne3\), let \(u_q\) be the integer number of copies of \(q\) paid by 3, and \(v_q\) the integer number of copies of 3 paid by \(q\). There are no self-returns. Set \(e_q=\tau_q+u_q\) at each leaf and \(e_3=\tau_3+\sum_{q\ne3}v_q\). The input/output logarithmic ratio at a leaf is
\[
 r_q=(\tau_q+u_q)\log_2 q-v_q\log_2 3.
\]
Choose \(K_q=1\) for all leaves and \(K_3=K-(s-1)\ge1\). This choice is possible since \(D\ge3^s\), hence \(K\ge s\). Choose parities of \(u_q\) and \(v_q\) so every \(e_q\), including \(e_3\), is even. Each pair can be chosen arbitrarily large in those parities and to satisfy
\[
 0<K_q-r_q<\frac{\Delta}{2(s-1)} .
\]
Indeed, write \(u_q=u_0+2n\) and \(v_q=v_0+2j\) in the prescribed parities. After dividing by \(2\log_2 3\), approximation from below in an open interval is a dense irrational rotation of step \(\log q/\log3\), irrational by unique factorisation. Once \(n\) is large, the approximating \(j\) is positive and arbitrarily large as well.

At the hub the ratio is
\[
 r_3=\left(\tau_3+\sum_{q\ne3}v_q\right)\log_2 3-
       \sum_{q\ne3}u_q\log_2q .
\]
Summing yields \(\sum_q r_q=\log_2D\) exactly. Thus the remaining deficit \(K_3-r_3=\Delta-\sum_{q\ne3}(K_q-r_q)\) lies in \((\Delta/2,\Delta)\). Define the abstract group abundance \(\mathcal A_q=2^{K_q-r_q}\). Each abundance lies strictly between 1 and 2 and \(\prod_q\mathcal A_q=2^K/D\). Each group obeys the exact compressed incoming/outgoing identity with the assigned integer payments, and so does every cut. Every group can be assigned an initial repeated-row dyadic cost of one, consistent with the chosen even exponents. Since no group has a simple self-return, all ordered-return and phase-free repayment lower bounds are trivial. The residual graph has one source SCC, and its incoming binary transfer equals \(D\).

All leaf and hub exponents can grow arbitrarily at each fixed \(a\) in this model. Thus exact packet multiplicities, integral cost rounding, cut balances, actual binary-row arithmetic, and the self-return inequalities do not imply a bound in the dominant transfer regime away from the dyadic endpoints. The missing condition is the actual residual arithmetic: the assigned outgoing products and group abundances need to arise from the successors of the concrete odd prime powers and their simple descendants. In particular the model is not a family of unitary perfect numbers.


At \(a=6\) the binary transfer is \(D=39=3\cdot13\). An exact small ledger has \((e_{13},e_3)=(4,10)\), packets \(3\to13\) of valuation three and \(13\to3\) of valuation nine, and costs \((K_{13},K_3)=(1,5)\). Its abstract abundances are \(39366/28561\) and \(70304/59049\), both between one and two, and their product is \(64/39\). This verifies the budget model without numerical approximation. It also makes the arithmetic failure explicit, since \(13^4+1=28562\) is not divisible by 3.

## An exact tariff that detects the missing arithmetic

In the abstract star, a leaf of cost one has no actual simple descendants if it is realised. With even exponent and prime base different from 3, its actual successor is \(2\bmod3\), so direct payment to 3 is impossible. The following general test records this and works with arbitrary branching.

In an actual repeated-donor SCC \(Q\) of size at least two, let \(i_q\) denote valuation arriving from outside \(Q\), and \(b_q=e_q-H_q\) total outside-self valuation. Thus \(c_q=b_q-i_q\) is the number of valuation units at \(q\) available to other donors in \(Q\). Let \(m_p\) count simple vertices returning to \(p\). Consider any set \(P\subseteq Q\) such that no marked simple vertex of a donor \(p\in P\) pays any other recipient in \(Q\). Donors with no simple self-return always qualify.

For each \(p\in P\), the exact candidate set is \(N_{\rm ex}(p)=\{q\in Q\setminus\{p\}: q\mid p^{e_p}+1\}\). Use \(N(p)=N_{\rm ex}(p)\) or any superset within \(Q\setminus\{p\}\) defined by necessary conditions, for example
\[
 v_2(q-1)>v_2(e_p),\qquad 2q\le p^{e_p}+1.
\]
The phase condition follows since the order of \(p\bmod q\) has dyadic valuation exactly \(v_2(e_p)+1\). Every \(p\in P\) without an unmarked simple vertex must use some actual direct recipient in \(N(p)\): strong connectivity forces an internal outgoing edge, and its marked rows cannot provide one by definition. Select one valuation unit for each such donor. No receiver \(q\) can be selected more than \(c_q\) times. Thus at least
\[
 h=\max_{P'\subseteq P}\left(|P'|-\sum_{q\in\bigcup_{p\in P'}N(p)}c_q\right)_+
\]
distinct donors have unmarked simple vertices. Their group dyadic costs give the exact cut lower bound
\[
 K_Q\ge \sum_{p\in Q}\bigl[v_2(p^{e_p}+1)+m_p\bigr]+h.
\]
Since \(I_Q/O_Q=2^{K_Q}/\mathcal A_Q>2^{K_Q-1}\), this is a corresponding exterior-input requirement. Multiplying the phase-free return factors \(R_p\le2^{m_p}\) also gives
\[
 \frac{I_Q}{O_Q}>
 2^{\,\sum_{p\in Q}v_2(p^{e_p}+1)+h-1}
 \prod_{p\in Q}R_p .
\]
The Hall term pays for unmarked simple vertices, so it is additive in cost with the marks used for the repayment factors. For a source SCC its input \(I_Q\) is the binary transfer to \(Q\).

For a version requiring only phases and receipt counts, use \(P\) consisting of the donors with \(H_p=0\). For any integer \(u\ge0\), take \(P'=\{p\in P:v_2(e_p)\ge u\}\). Then \(h\) is at least
\[
 \left(\#\{p\in P:v_2(e_p)\ge u\}
       -\sum_{q\in Q:\,v_2(q-1)>u}(b_q-i_q)\right)_+ .
\]
This test becomes stronger when most possible high-phase receipts are already supplied from outside the cut, even if the eligible receiving support itself grows.
