# Excluding simple 13 and 41 after the Fermat source

The downstream group with input \(641^2\), dyadic cost 19 and
abundance \(2^{19}/641^2\) cannot have sixteen additional
repeated bases and exactly two simple rows 13 and 41. The
[standalone verifier](erdos1052-residual-641-square-thirteen-forty-one.py)
closes every exponent on 641.

All 19 rows cost one. The
[simple-13 abundance propagation](erdos1052-residual-641-square-thirteen.py)
forces \(3^2\). Its odd successor supplies 5, so the row at
5 is mandatory. The cube at 5 overfills the row at 3. Exact
search excludes exponents four and five, and the relaxation
which reserves an unbounded row at 5 with abundance at most
\(A(5^6)\) excludes every higher exponent. Here \(A(x)=1+1/x\).
Thus 5 has exponent two.

The fixed rows are \(13,41,3^2,5^2\). The simple successors
at 13 and 41 supply two copies of 7. The exponent at 7 is
even by dyadic cost one. If it were two modulo four, its
successor would supply at least two copies of 5, in addition
to the existing copy from \(3^2\). Therefore the exponent at
7 is divisible by four. The successor of \(641^3\) overfills
the row at 3, since 41 already supplies one copy. In
particular the exponent at 641 cannot be three.

## Exhausting the exponent at 641

The exact search for \(641^2\) uses the rational abundance
target and the exact successor ledger. For each of the next
six classes, write the exponent as \(d\) times an odd
integer. The known odd successor \((641^d+1)/2\) divides
the actual output. The verifier retains all its factors,
reserves the 641 row, and allows its abundance to range
between one and \(A(641^m)\), where \(m\) is the stated
minimum exponent. This admits every actual row in that
class.

| Class on the exponent of 641 | Minimum exponent | States | Largest next-value bound |
| --- | ---: | ---: | ---: |
| Exactly two | 2 | 139,549 | 116,037,464,074,052 |
| Odd | 5 | 112,625 | 28,645,384,610,829 |
| Twice an odd integer | 6 | 121,448 | 31,845,884,431,786 |
| Four times an odd integer | 4 | 19,448 | 215,861,258,296 |
| Eight times an odd integer | 8 | 11,733 | 79,217,082,411 |
| Sixteen times an odd integer | 16 | 1,446 | 257,011,062 |
| Thirty-two times an odd integer | 32 | 19,443 | 79,217,082,411 |
| Divisible by 64 | 64 | 197,621 | 1,678,130,363,329,339 |

For the last class let \(e\) be the actual exponent. Any
prime \(q\) that divides the odd output from 641 has
multiplicative order for 641 divisible by 128, since
\(641^e\equiv-1\pmod q\) and \(64\mid e\). Therefore
\(q\equiv1\pmod{128}\). None of the four fixed rows can receive
this output, and 641 cannot receive its own output. There
are at most fourteen recipient rows. Their values multiply
to at least \((641^e+1)/2\), since their exponents must
cover the supplied prime powers. Consequently at least
one recipient row has value at least
\[
M=6{,}454{,}295{,}567{,}028,\qquad
2(M-1)^{14}<641^{64}+1.
\]

The last replay reserves this row anonymously, with
abundance at most \(A(M)\), and also reserves the 641 row
with abundance at most \(A(641^{64})\). It places no
constraint on the factorisation of the unknown odd output.
If another tested row supplies the anonymous base, the
replay can designate it at its first appearance among
tested successors. The relaxation rejects every ordered
completion, finishing the last exponent class.
