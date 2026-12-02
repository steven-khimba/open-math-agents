# The p=3 simple-third-row return

Consider the `B=0` Mersenne-supplier branch with a simple third row,
in the notation of [the existing reduction](erdos1052-sole-core-terminal-exclusions.md):
\[
 q=\frac{3^e+1}{4},\qquad q+1=2^c r,\qquad
 r+1=2^z3^v,
\]
where \(e\ge3\) is an odd prime, \(r,q\) are primes, and \(c,z\ge1\).
The sole-repeated-base certificate shows that any unbounded family in
this branch eventually has supplier \(p=3\). This note considers the
further subcase \(v>0\); it does not exclude \(v=0\).

Put
\[
 t=c+2=\nu_2(3^e+5),\qquad r=\frac{3^e+5}{2^t}.
\]
The compressed supplier loss gives \(D=3^{e-v}>1\), so \(e>v\).
Since \(r\equiv-1\pmod3\) and \(q+1\equiv2\pmod3\), the equation
\(q+1=2^c r\) forces \(c\) even. Therefore \(t\ge4\) is even, and
\(3^e+5\equiv0\pmod{16}\) implies \(e\equiv3\pmod4\).

Substituting the expression for \(r\) in the return equation gives
\[
 2^t+5=3^v\bigl(2^{t+z}-3^{e-v}\bigr).
\]
The bracket is nonzero modulo 3 since \(e>v\). Consequently
\[
 v=\nu_3(2^t+5),\qquad
 3^{e-v}+\frac{2^t+5}{3^v}=2^{t+z}. \tag{1}
\]
This is an exact necessary reduction, not a contradiction. It could be
used to attack the only possible unbounded-supplier-base case without
first resolving arbitrary fixed-transfer binary forests.

The companion [bounded scan](erdos1052-p3-simple-return-scan.py)
checks the local return equation, not the existence of a unitary perfect
number. Over odd \(3\le e<100000\) it reports only \(e=3,5\), both with
\(v=0\), and no required-return case \(v>0\). This finite computation
is not an exclusion for unbounded \(e\).

Subsequent work gives a [complete classification of this local p=3 branch](erdos1052-p3-classification.md): positive return is impossible and zero return leaves only transfer 243. The resulting transfer-243 core has since been [excluded without a terminal cap](erdos1052-uncapped-243-gap.md).
