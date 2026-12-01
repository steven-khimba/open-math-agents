# A small repeated base is required after a cost-14 Fermat source

For binary transfer \(2^{32}+1\), suppose the unique source component
at \(6{,}700{,}417\) has exterior output divisible by 641 and dyadic
cost 14. The [source cut](erdos1052-residual-f5-source-cut.md) gives
output exactly 641. The residual group downstream then has input
\(641^2\), dyadic cost 19 and abundance \(2^{19}/641^2\).
This forces **another repeated base strictly below 8,000** in the
downstream group. In particular 641 cannot be its sole repeated base.

Suppose all other repeated bases are at least 8,000. Remove the
repeated powers, and every simple supplier of a repeated base with
its simple ancestors. The remaining simple forest is pure, by the
[charged-path deletion argument](erdos1052-prime-transfer-spectrum.md#removing-charged-paths).
It omits simple 3 because the entire downstream abundance is below
\(4/3\). For a removed path starting at a supplier \(p\), the path's
abundance is at most \((p+1)/(p-1)\). Overlap between paths can only
lower their combined abundance. Charge a path at one receiver, using
641 whenever it divides \(p+1\). For all other receiver choices,
\(p+1\ge2\cdot8000\) and the loss factor is at most \(8000/7999\).

The only simple suppliers of 641 with \(p+1<16000\) are the primes
7,691 and 15,383, found by checking \(p\equiv-1\pmod{1282}\).
At these two suppliers use the exact path bounds \(7692/7690\) and
\(15384/15382\). For the other suppliers of 641 use the same bulk
bound \(8000/7999\). Apart from the \(641^e\) row there are at most
18 rows, including both repeated powers and simple supplier starts.
Each other repeated power also has abundance below \(8000/7999\).
The two exceptional bounds exceed the bulk bound. Thus the deleted
abundance is at most
\[
 \left(1+\frac{1}{641^2}\right)
 \frac{7692}{7690}\frac{15384}{15382}
 \left(\frac{8000}{7999}\right)^{16}.
\]

The [exact replay](erdos1052-residual-641-square-gap.py) divides the
target \(2^{19}/641^2\) by this bound to obtain a lower bound above
\(1.272926\) for the retained pure forest abundance. Its upper bound
is the target itself, below \(1.28\). The exact pure forest search
rules out the interval \([1.272926,1.28)\) with simple 3 omitted in
55 states. This proves the claimed small repeated receiver in that
downstream case.
