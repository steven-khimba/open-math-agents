# Transfer 25 forces a binary simple row at 3

Every unitary-perfect configuration with binary transfer \(T=25\)
has 3 as a simple row in its binary group. In particular 3 cannot be
absent or appear as a residual base. Suppose instead that the simple
binary forest omits 3. Exact transfer support \({5}\) then precludes
any binary successor from supplying a factor 3: a repeated recipient
would put 3 into the transfer, while a simple recipient would belong
to the binary group. We derive a contradiction using an unrestricted
no-three forest gap.

The binary group has abundance equal to the dyadic mantissa
\[
                         W=\frac{25}{16}.
\]
Its origin \(2^a\) contributes \(1+2^{-a}\), so its simple forest
would have abundance
\[
            A_{\rm forest}
              =\frac{25/16}{1+2^{-a}}
              =\frac{25\,2^a}{16(2^a+1)}.             \tag{1}
\]

The unrestricted power-of-five gap with simple 3 omitted certifies
that such a forest cannot have abundance in
\[
                         [151/100,2).
\]
This certificate allows arbitrary terminal count, arbitrary forks,
and return positions anywhere in the forest. It replays in 1,495
states with the repository script
\(erdos1052-four-terminal-three-gap.py\).

For \(a\ge5\), (1) is increasing and
\[
 A_{\rm forest}\ge
 \frac{25\cdot32}{16\cdot33}
 =\frac{50}{33}>\frac{151}{100}.
\]
Therefore \(a\le4\). Since an odd \(a\) makes
\(3\mid2^a+1\), the absence of binary supply to 3 forces \(a\) to
be even. Only \(a=2,4\) remain.

At \(a=2\), the seed is \(2^2+1=5\), so the binary transfer is only
5, not 25. At \(a=4\), the seed root is 17 and
\[
                         17+1=2\cdot3^2,
\]
which supplies 3, contrary to the assumption that 3 is absent from
the simple binary forest and from the transfer. Both cases are impossible.

Thus every actual transfer-25 configuration contains simple binary 3.
In particular, the three-row residual ledger with repeated base \(3^2\)
is excluded. This does not exclude other possible transfer-25 ledgers.
