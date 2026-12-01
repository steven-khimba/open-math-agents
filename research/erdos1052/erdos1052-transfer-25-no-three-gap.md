# A no-three-gap exclusion of the transfer-25 ledger

For the residual rows \(5^3,3^2,7\), the identities
\[
 5^3+1=2\cdot3^2\cdot7,\qquad
 3^2+1=2\cdot5,\qquad
 7+1=8
\]
show that the binary group must have transfer \(T=25\) and must
supply no additional copy of 3. This alone excludes the ledger,
without using the split-layer certificate.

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
which supplies the already saturated repeated base 3. Both cases
are impossible.

Thus the exact residual ledger is excluded solely by the unrestricted
no-three abundance gap and two elementary seed checks. The no-supply
condition at 7 is not needed.
