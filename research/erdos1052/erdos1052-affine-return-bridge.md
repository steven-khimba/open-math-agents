# The unique bridge of a subquadratic affine return

Use the notation of the [normalised budget](erdos1052-odd-index-normalised-budget.md). Fix the odd prime \(\ell\), cofactor \(u\) and \(\eta>0\). In a non-descent case with \(Q\le g^{2-\eta}\), write \(\mu=\gamma/2^{b'}\). The affine relation gives
\[
 I=1+\mu(D-1),\qquad \mu>1,\qquad
 A(H)=\frac{1+2^{-\kappa}}{1+2^{-a}}\frac{D}{D-1+1/\mu}.
\]
In particular \(1<D<I\le Q\). The high-to-low flow comes from a single row, the bridge, and the low-to-high flow is one copy of the prime \(I\). The bridge either has a high successor as well as a low payment, or it is the simple terminal row \(2D-1\).

Indeed, the odd successor of each high row and the portion retained high are both \(1\bmod Mg\). Their quotient, the payment sent low by this row, is also \(1\bmod Mg\). Two nontrivial such payments would give \(D\ge(Mg+1)^2\). Similarly two high prime units would give \(I\ge(2Mg+1)^2\). If the bridge has no high successor, its prime power is \(2D-1\), which is too small to be a repeated high row. A mixed bridge has prime power at least \(2D(2Mg+1)-1\).

The high set has at least one simple row. The displayed abundance gives \(\log A(H)\gg 1/D\) since \(\mu\) is either an integer at least two or a member of the fixed finite set \(\{\ell/2^i>1\}\). If all high rows repeat then
\[
 \log A(H)\le \sum_{j\ge1}(1+2Mgj)^{-2}=O(g^{-2}),
\]
contradicting \(D\le g^{2-\eta}\).

## If the bridge is terminal

Take the maximal pure simple chain ending at \(p_0=2D-1\). With \(r\) rows its bases are \(p_j=1+2^{j+1}(D-1)\) for \(0\le j<r\), since a pure simple predecessor has \(p_{j+1}+1=2p_j\). Its abundance telescopes to
\[
 A_{\mathrm{chain}}=\frac{2^r D}{p_{r-1}}=\frac{D}{D-1+2^{-r}}.
\]
Then \(2^r\le\mu\) for large \(j\) in the odd prime-power index \(g=\ell^j\). To see this, if there is a first length \(s\) with \(2^s>\mu\), then \(2^s\le2\mu\). The gap \(2^s-\mu\) is at least \(1/\ell\), since \(\mu\) is integral or its denominator is at most \(\ell\). The abundance of the first \(s\) chain rows would exceed \(D/(D-1+1/\mu)\) by a relative amount at least \(1/(2\ell \mu^2 D)\). This dominates \(2^{-\kappa}\) because \(\mu D=I+\mu-1\le 2I\le 2Q\).

If \(2^r=\mu\), then \(\gamma=1\), \(b'=-r\), and the top prime is \(p_{r-1}=I\). The low cut has exact abundance
\[
 A(L)=\frac{2^{C_L}I}{(2^\kappa+1)D}.
\]
Multiplying by the chain abundance and \(1+2^{-\kappa}\) gives 2 since \(C_L+r=\kappa+1\). The low rows plus the chain and the binary row \(2^\kappa\) therefore give a smaller unitary perfect number.

If \(2^r<\mu\), then \(p_{r-1}<I\). The top prime has exactly one incoming valuation, and its payer must be high, since the low-to-high payment has only the prime \(I\). The payer sends nothing low because the terminal bridge sends all of \(D\). If its sole high receiver were the top prime, it would send one unit and its own prime power would be \(2p_{r-1}-1<2I=o(g^2)\). It would then be another simple row extending the maximal chain. Thus the payer has at least two distinct high receivers.

The terminal case thus gives descent or a specific branching payer of the chain. For a mixed bridge, this argument gives the size bound above and leaves the rest of the high graph unrestricted.

## Following the incoming prime

If \(I\) is simple, follow its high successors as long as the chosen rows remain simple. At each step the base is at most \(I<g^{2-\eta}\), so there cannot be two high prime units in its successor. At a row other than the bridge all payments stay high, so the step is pure and moves from \(p\) to \((p+1)/2\). The moving prime is always \(1+(I-1)/2^k\) after \(k\) such steps.

A mixed bridge is too large to occur on this simple path. If the path reaches the terminal bridge then its chain gives the smaller unitary perfect number above. Otherwise it must reach a repeated high base among the \(O(\log g)\) values \(1+(I-1)/2^k\). If the incoming prime is itself repeated, it is the first such base.
