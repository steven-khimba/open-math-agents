# Additional Pratt-weight progressions for the D=243 core

These are experimental additions to the existing infinite sieve.  They use the
same necessary identities

\[
W_3(2^a+1)=5,\qquad W_{31}(2^a+1)=W_{61}(2^a+1)=0,
\]

and \(W_r(2^a+1)\leq1\) for odd primes
\(r\notin\{3,31,61\}\).  If \(q\mid2^d+1\) and \(a/d\) is odd, then
\(q\mid2^a+1\), so any lower-bound violation at exponent \(d\) excludes the
whole progression \(a\equiv d\pmod {2d}\).

The companion PARI certificate checks primality, divisibility and all recursive
Pratt weights.  It gives the following progressions.

* \(a\equiv152\pmod{304}\): 257 and 27361 both divide \(2^{152}+1\),
  and each has 11-weight one, so the total 11-weight is at least two.
* \(a\equiv206\pmod{412}\): 5 and 41201 divide \(2^{206}+1\).
  Their total 3-weight is six (and their 5-weight is at least two).
* \(a\equiv218\pmod{436}\): 5 and 5669 divide \(2^{218}+1\).
  Their total 3-weight is six (and their 5-weight is at least two).
* \(a\equiv226\pmod{452}\): 5 and 58309 divide \(2^{226}+1\), and
  their total 5-weight is at least two.
* \(a\equiv209\pmod{418}\): 3, 419, 683 and 174763 divide
  \(2^{209}+1\), and their total 3-weight is nine.
* \(a\equiv233\pmod{466}\): 27961 divides \(2^{233}+1\) and has
  positive 31-weight, already impossible.

Complete seed factorisations give eight further classes with
\(v_2(d)=1\).  All have 3-weight greater than five:

| base \(d=2p\) | 3-weight of \(2^d+1\) | excluded progression |
| ---: | ---: | ---: |
| 214 | 50 | \(a\equiv214\pmod{428}\) |
| 254 | 60 | \(a\equiv254\pmod{508}\) |
| 262 | 69 | \(a\equiv262\pmod{524}\) |
| 274 | 65 | \(a\equiv274\pmod{548}\) |
| 278 | 61 | \(a\equiv278\pmod{556}\) |
| 298 | 75 | \(a\equiv298\pmod{596}\) |
| 314 | 77 | \(a\equiv314\pmod{628}\) |
| 362 | 82 | \(a\equiv362\pmod{724}\) |

None of these fourteen base exponents is an odd multiple of an existing base
\(10,12,14,21,27,30\), so none is subsumed by the progressions in
`erdos1052-pratt243-infinite-sieve.md`.  The separate new result for
\(v_2(a)=1\) and prime odd part at most 97 does subsume the additional
experimental class \(a\equiv178\pmod{356}\) (odd part 89), so that class is
deliberately omitted here.  The classes with bases 206, 214, 218, 226, 254,
262, 274, 278, 298, 314 and 362 have prime odd parts 103, 107, 109, 113,
127, 131, 137, 139, 149, 157 and 181, all beyond that stated cutoff.

## Broader experiment and barrier

A lower-bound sieve using every eligible prime \(q\le100000\) rejected 29,780
of the 50,000 exponents in the finite interval \(1\le a\le50000\).  Thus
20,220 survived this *partial* test, a finite-range survivor fraction of
40.44 percent.  This is not a density theorem.  Powers of two were especially
poorly seen: for example at \(a=128\) none of those small primes divided the
seed.  This supplies counterevidence to the idea that a fixed finite set of
small order classes could make the Pratt sieve cofinite.

A best-effort full factorisation scan also found every completed exponent from
81 through 240 to violate the Pratt identities, usually by a very large
3-weight.  It was not a certificate for that interval: recursive factorisation
timed out for several exponents in the recorded run; timeout sets are environment-dependent.  This finite scan
should therefore be treated only as reconnaissance, not as an extension of the
proved \(a\le80\) bound.

Replay:

```text
python3 erdos1052_wild_progressions_replay.py
```
