# Core bound for the two unresolved one-square candidates

The two unresolved candidate intervals in
`dec16-conic-convergents.log` contain no foreign powerful number whose
squarefree core is at most $10^8$. This raises the previous exact core screen
from $10^4$ by four orders of magnitude. It does not certify either interval,
because an intruder with larger squarefree core remains possible.

## Exact scan

Every positive powerful integer has a representation

\[
q=a^2b^3
\]

with $a>0$ and squarefree $b>0$. The new scan is stronger than needed at
the finite stage because it checks every integer $b\le 10^8$, without
assuming squarefreeness. For each $b$, it calculates

\[
a=\left\lfloor\sqrt{(U-1)/b^3}\right\rfloor
\]

by PARI/GP's exact integer `sqrtint`. Therefore $a^2b^3$ is the largest
product having that $b$ below the upper endpoint $U$, and comparing this
single value with the lower endpoint $L$ is exhaustive for that row.

In each interval the only representation found has $b=1$ and is exactly the
known middle square:

* interval 1 has middle square
  `1862432836458178953651410877227852401104925325750801283418008100`;
* interval 2 has middle square
  `136333120111810097152785832796526315367802499855544623294944295314963524`.

The full $10^8$ run is in `dec19-one-square-core-scan.log`. Run it with:

```bash
printf 'B=100000000;read("erdos938/dec19-one-square-core-scan.gp")' | gp -q -f
```

An independent Python loop using `math.isqrt` reproduced both results through
$b\le10^6$. The earlier convergent scan independently supplies the same
negative result through $b\le10^4$.

## Complementary scan and remaining scale

The [second GP scan](dec19-small-a.gp) checks all positive \(a\le10^7\)
by taking the integer cube root of \(\lfloor(U-1)/a^2\rfloor\) to get the
largest possible \(b\) for each row. Neither interval has a hit. The
[log](dec19-small-a.log) includes a positive control recovering
\(108=2^2\cdot3^3\). For the first scan's sole nonempty row, \(b=1\),
the integer immediately below the middle square root has square at most
\(L\) in both cases. This rules out a second square in that row.

Consequently any additional powerful number in either interval must
satisfy **both** \(a>10^7\) and \(b>10^8\). A complete scan could test
both variables separately up to \(U^{1/5}\), since if both exceed that
threshold, \(a^2 b^3>U\). These thresholds are approximately
\(4.5\times10^{12}\) and \(1.7\times10^{14}\). Both candidates remain open.
