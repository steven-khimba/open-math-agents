# Short exact-minimal cut transitions have uniformly bounded runs

Let an infinite ordinary supplier forest have finite fixed gain \(R=q^w/2^D\), with all \(w\) actual repeated charges in each cut under discussion. For a finite downward-closed cut, let \(S\) be the total binary span, put \(s=S+D\), and let \(P\) be the squarefree product of ordinary terminals. A minimal cut has \(P=2^s+1\). Call a nested transition between minimal cuts short if \(s<s'\le2s\).

For cuts with \(s\ge4\), at most three consecutive transitions can be short. Thus an infinite nested sequence of minimal cuts contains infinitely many gaps with \(s'>2s\). This is a reconstruction restriction on exact defect-one cuts; it does not assert that these cuts occur in every forest.

## Terminal arithmetic of a short transition

The [minimal-cut ledger](minimal-dyadic-cut-terminal-ledger.md) shows that the new labels of any short transition lie on a single upward path. Each new label exceeds \(2^s\). There is exactly one new terminal. All new vertices are neutral because the cuts already contain every charged vertex.

If \(v_2(s)\ne v_2(s')\), the old and new terminal products are coprime. Thus the final new terminal is the prime \(2^{s'}+1\), and \(s'\) must be a power of 2. If the depths agree, put \(A=2^{v_2(s)}\), \(Y=2^A\), \(s=Au\), and \(s'=Av\) with odd \(u<v\). The old persistent product is \(Y^{\gcd(u,v)}+1\), so the ratio \((Y^v+1)/(Y^{\gcd(u,v)}+1)\) is the new terminal prime. Each cyclotomic factor associated to a divisor of \(v\) not dividing \(\gcd(u,v)\) is greater than one. There can therefore be only one such divisor. Equivalently \(v=\ell^j\) and \(\gcd(u,v)=\ell^{j-1}\), where \(\ell\) is an odd prime.

Whenever the old odd index \(u\) is already a prime power, the new index in a same-depth short transition is therefore prime. Indeed \(j\ge2\) would force \(u=\ell^{j-1}\) since \(u<v\) and both are prime powers with positive common \(\ell\)-valuation. Then \(v\ge3u\), contradicting shortness.

## Exact unary reconstruction between prime indices

Suppose both \(u<v\) are odd primes and depth is unchanged. The two terminal lists consist of the persistent factors of \(Y+1\) and one additional prime each, namely \((Y^u+1)/(Y+1)\) and \((Y^v+1)/(Y+1)\). The new path is therefore purely unary from the old additional prime. All persistent factors are spectators at every step. Write \(\Delta=A(v-u)\), let \(b_i\) be the successive unary shifts, and put \(B_i=b_1+\cdots+b_i\). The exact terminal ledger gives
\[
 \sum_i 2^{\Delta-B_i}=
 \frac{2^\Delta-1}{Y+1}=
 \sum_{j=0}^{(v-u)/2-1}Y^{2j}(Y-1).
\]
The exponents on the left are distinct. Hence their exact binary positions are the disjoint blocks \(2jA,\ldots,(2j+1)A-1\). Read upwards from the old terminal: each block first performs one shift of size \(A+1\), then \(A-1\) unit shifts. Its composite map is \(x\mapsto Y^2x-(Y-1)\). Applied to \((Y^m+1)/(Y+1)\) it yields \((Y^{m+2}+1)/(Y+1)\). Thus every intermediate odd index \(m=u+2,u+4,\ldots,v\) yields an actual prime vertex. Each such \(m\) must itself be prime by cyclotomic factorization.

In particular no sequence of these prime-to-prime transitions starting at index at least 5 can contain two transitions, because among any three consecutive odd indices beginning at 5 or above one is a composite multiple of 3. In a same-depth run, the first short edge reaches an odd prime power at least 3. If there is a second it reaches an odd prime at least 5. All subsequent edges are prime-to-prime, so at most one additional edge can follow. This gives at most three same-depth short edges.

At depth \(A=1\) there is a stronger bound. Here every cut with odd \(s\) has ordinary 3 as a terminal. Every other label in that cut is \(1\bmod3\), since otherwise its shift consumes the terminal 3. Thus \((2^s+1)/3\equiv1\pmod3\) and \(s\equiv1\pmod6\). Moreover a short edge cannot reach a prime index \(\ell\). Its new neutral terminal would be \(p=(2^\ell+1)/3\), with \(v_2(p+1)=2\). But \(p\) and all its ordinary children are \(1\bmod3\), so neutrality forces an odd binary valuation. Thus a same-depth short edge at \(A=1\) must end at a proper odd prime power. There cannot be a next same-depth short edge, which would have to end at a prime index.

## Changing depth forces a single bit

Suppose depth changes on a short transition. We already know that \(s'\) is a power of 2 and that the final vertex is the sole terminal \(2^{s'}+1\). Put \(t=s'-1\), which is odd. The final shift is \(2(2^t+1)\); it consumes ordinary 3 because the final vertex is neutral. As no new label can be 3, the old cut has 3 as a terminal. In particular \(s\) is odd. Every ordinary label present by the final cut other than 3 and the final vertex is \(1\bmod3\) because 3 has its unique supplier at the final vertex.

If \(s'-s>1\), the final shift's binary span 1 implies that a penultimate new vertex \(r\) exists. Its value divides \(2^t+1\). Every other ordinary child of the final vertex is an old terminal, and every common prime divisor of \(2^s+1\) and \(2^t+1\) must be such an old child by uniqueness. Since both products of ordinary primes are squarefree, this shows
\[
 r=\frac{2^t+1}{2^{\gcd(s,t)}+1}.
\]
The prime quotient forces \(t\) to be an odd prime power and \(\gcd(s,t)\) its preceding prime power. But a Mersenne number \(2^k-1\ge7\) cannot be a proper prime power. An even exponent would give \(q^j+1\equiv2\pmod8\), and an odd exponent \(j>1\) makes \(q^j+1\) have the odd factor \((q^j+1)/(q+1)>1\). Consequently \(t\) is prime and \(\gcd(s,t)=1\). Now \(r=(2^t+1)/3\) has \(v_2(r+1)=2\), using \(t\ge3\). This is impossible. The vertex \(r\) and all its ordinary children are \(1\bmod3\), and its shift is neutral, so its binary valuation must be odd. Thus \(s'-s=1\).

After a change the new exponent \(s'\) is a power of 2. A following same-depth exponent must be at least \(3s'\). A following different-depth short exponent would have to be \(2s'\), impossible since a depth change requires one bit. So a change ends the short run. It cannot follow a same-depth short edge either. Its starting exponent \(s=2^k-1\) is odd, and such an edge at depth \(A=1\) could reach it only if it were a proper prime power. Hence a change is isolated within short runs. Together with the same-depth bound at arbitrary \(A\), this proves the overall maximum of three.
