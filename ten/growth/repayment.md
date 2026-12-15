# An elementary lower bound for repayment to the first repeated supplier

This supersedes (6)–(8) of the [direct supplier estimate](../mass-new/dominant_simple_circulation.md). No abc input, exact-once hypothesis or parity restriction is needed for the following inequalities. The limiting statements assume the indicated dominant regime.

Let p=2^t D−1 be simple. Follow its simple suppliers up to the first repeated supplier Q=q^e. Write x=Ap−K for the last simple prime, with A≥1, 0≤K<A, and Q+1=mx. Direct supply has A=1 and K=0. For any positive B,d put g=gcd(Q,Bp+d). Then

    Q/g ≥ (p−1)/(d+2B).                                    (1)

Indeed

    BQ + m(Ad+BK)+B = mA(Bp+d),

so g divides the positive integer m(Ad+BK)+B≤mA(d+2B). Also Q+1>mA(p−1), hence Q≥mA(p−1). This proves (1). [Escape.repayment](Escape.lean) checks the general divisibility. Independent review checked both applications below.

## Binary input

With h=a−t≥0, B=2^h and d=D+2^h, we have Bp+d=D(2^a+1). The entire binary payment into q divides g. Thus the product of q-powers paid by odd rows is at least (p−1)/(D+3·2^h). Excluding p itself loses at most another factor D. If h=o(a) and log₂ D=o(a), the other odd rows pay at least a−o(a) bits. This is a lower bound, with no assertion that the total is asymptotic to a.

## Localising repayment inside the predecessor

Use the [predecessor](pruning.md) J, p>4M, B=2^s and Bp+d=O. Here the repeated endpoint belongs to J, and the q-part of O measures exactly the part of Q unpaid by J, since q≠p. Therefore

    ∏_{y in J} q^v_q(y+1) = Q/g ≥ (p−1)/(3M).

No self-payment is possible. Among k−1 other rows at least one therefore pays at least log₂((p−1)/(3M))/(k−1) bits. In the polynomial peak regime M≤a^β, β<8/5, the earlier closed-run estimate makes log₂ p=a−o(a), with k=O(log a). This forces a donor inside J with log₂(y+1)≫a/log a. This donor may be one of the simple ancestors and cannot automatically be counted a second time. No upper bound on this repayment has been established.
