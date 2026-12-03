# The binary height-one branch with 9 dividing the odd part

Let an H2 witness have repeated part \(5^e\) with \(v_2(e)=2\).
Suppose \(a=2m\), \(m\) odd, \(9\mid m\), and the binary charge
\(w\le555\). Then \((a,e)=(18,4)\). In particular no witness with
repeated part \(5^{556}\) lies in this branch.
[Exact rational and divisibility replay](check_q5_t1_nine_factor.py) · [Output](q5-t1-nine-factor.out)

The binary seed inherits \(4^9+1=5\cdot13\cdot37\cdot109\).
Its ordinary closure contains exactly the forced labels
\(\{3,7,11,13,19,37,109\}\), with charge three from the seed
and the shifts of 19 and 109. The core inherits the forced
subtree \(313\to157\to79\). Their combined gain is about
\(1.996797494643\). Write \(L\) for 2 divided by this exact
fixed gain. All other ordinary vertices have label greater
than 623, since one label \(p\le623\) would have gain greater
than \(L\). The available gain of any ordinary packet disjoint
from the fixed vertices is at most \(L\).

Write \(R_w=5^w/2^{\lfloor\log_2(5^w)\rfloor}\).
The full binary gain is exactly \(R_w/(1+2^{-a})\). A smaller dyadic
multiple gives gain less than 1. A larger one gives gain at least
\(2/(1+2^{-a})\), which together with the pre-paid gain \(320/313\)
exceeds 2 because \(a\ge18\). Thus the fixed
binary gain is at most \(R_w\) and the fixed core gain is at
most \(2/R_w\). Testing these two conditions for
\(3\le w\le555\) leaves only 3 and 149. In particular at most
146 binary charges remain.

If \(27\mid m\), the binary seed also forces
\(246241\to123121\to61561\to30781\to15391\to13\),
duplicating 13. If \(5\mid m\), it forces 41 from
\(4^5+1=25\cdot41\), duplicating the supplier of ordinary 3.
For an odd prime \(\ell\ne3,5\) dividing \(m\), use the first
Aurifeuillean factors
\[
 H_\sigma=2Y^2+2\sigma Y+1,\qquad
 Y=2^{(\ell-1)/2},\quad \sigma\in\{-1,1\}.
\]
Their product is \(4^\ell+1\). Strip the single 5 from the
factor divisible by it. The resulting packets are disjoint
from the fixed binary forest because
\(\gcd(4^\ell+1,4^9+1)=5\), and ordinary suppliers are unique.
Classes \(\ell\equiv5,7\pmod8\) give negative ordinary
factors modulo 3 after stripping 5, hence a second supplier
of ordinary 3. In the remaining classes the indices 11, 17
and 19 force respective extra ordinary labels 397, 137
and 229, all below the permitted cutoff. Thus \(\ell\ge41\).
[Related Aurifeuillean residue calculation](q5-t1-charge-bounds.md)

If a packet's local charge is \(v\), set \(j=v+1\) for the
divided factor and \(j=v\) for the untouched factor. Its
gain is a dyadic multiple of \(5^j/C_\sigma\) with
\(C_\sigma=1+\sigma/Y+1/(2Y^2)\) and
\(|C_\sigma-1|\le2^{-20}+2^{-41}\). The replay checks every
\(1\le j\le147\). Gain in \([1,L]\) implies that the
dyadic multiple is \(R_j/C_\sigma\) and forces \(j=146\).
If the untouched factor has charge zero and positive sign,
its only gain at least 1 is at least \(2/C_+>L\).
If its sign is negative, then \(\ell\equiv1\pmod8\) and
\((\ell-1)/2\) is even. The neutral ladder obstruction
applies because the packet contains neither ordinary 3 nor a
charge. Thus both packets would need adjusted charge 146,
requiring \(145+146\) local charges, above the available 146.
[Neutral ladder proof](q3-t1-aurifeuille.md)

This leaves \(m=9\). The binary forest is exactly its
forced closure and has charge \(w=3\). The balance and the
normalized binary gain force core dyadic span
\(\lfloor\log_2(5^3)\rfloor=6\). The mandatory core
subtree uses it all, with shifts of dyadic valuations 1, 1
and 4. Every other ordinary vertex would spend at least
one additional unit. Therefore the core seed is
\(5^e+1=2\cdot313\), giving \(e=4\).

The related pure-power case \(m=3\) also fails at every
\(v_2(e)=2\): its binary seed \(4^3+1=5\cdot13\) has
ordinary closure \(13\to7\) and charge one. Its core span
is necessarily \(\lfloor\log_2(5)\rfloor=2\), below the
required six. Hence the only \(a\ge5\) of the form
\(2\cdot3^h\) in this core-height class is the known \(a=18,e=4\).
