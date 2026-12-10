# Saturated odd origins in the indirect width-nine case

Consider the [remaining two-repeat fixed core](erdos1052-width9-two-three-repeats.md)
with least repeated base `p<q`. Suppose `p^e` has odd exponent,
does not supply `q` directly, and fills all three simple slots itself.
No simple row can supply another simple row, since all their incoming
valuations are already full. The row at `q` must send its entire odd
output to `p`.

The odd prime factors of `p+1` are simple rows below `p`, since
`q>p` and every odd factor is at most `(p+1)/2`. Each appears
only once by the receiving cap and does not divide `e`, by LTE.
Consequently these baseline factors do not occur again in the
alternating quotient. Each baseline simple row is a Mersenne prime:
it is smaller than both repeated bases, and all other simple slots
are already filled, so its successor has no odd recipient.

In the non-Mersenne case there is at least one baseline simple prime,
leaving at most two higher primitive recipients. Bang–Zsigmondy
therefore forces the odd exponent to be `r` or `r²` for an odd
prime `r`. In the saturated `e=r²` case there is exactly one
baseline prime and the remaining two simple primes are exactly

    x = (p^r+1)/(p+1),    y = (p^(r²)+1)/(p^r+1).

There is one distinct primitive recipient at each order, `2r` and
`2r²`, and the simple caps force valuation one at each. No odd
baseline factor can supply either quotient, as proved above.

Both `x,y` are 1 modulo `p`. Neither can pay `p`, and neither
can supply another simple prime. Thus both have a sole odd recipient,
`q`, and their successors are

    x+1=2^c q^u,    y+1=2^d q^v,     u,v≥1.

Modulo `q` the first equation gives `p^r=−p−2` and the second
gives `p^(r²)=−p^r−2=p`. Consequently

    ord_q(p) divides r²−1.

The same argument for a saturated prime exponent and exactly two
baseline primes forces both baseline primes to be Mersenne and the
unique primitive simple recipient to send solely to `q`.
The congruence above uses the two separate higher layers of `r²`.

This leaves a pair of explicit prime-power successor equations in the
square-exponent case. The order constraint alone does not exclude it.
