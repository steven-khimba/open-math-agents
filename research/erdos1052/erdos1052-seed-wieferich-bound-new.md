# A finite-range bound for the Wieferich excess in a binary seed

Let

\[
 S=2^a+1
\]

and, for every odd prime \(q\mid S\), put

\[
 d_q=\frac{\operatorname{ord}_q(2)}2,
 \qquad
 \lambda(q)=v_q(2^{d_q}+1).
\]

Thus \(d_q\mid a\), \(a/d_q\) is odd, and odd-prime LTE gives

\[
 v_q(S)=\lambda(q)+v_q(a).
 \tag{1}
\]

Also \(\lambda(q)=v_q(2^{q-1}-1)\).  Consequently a positive
contribution \(\lambda(q)-1\) is possible only when \(q\) is a
base-two Wieferich prime.  Define the (unweighted) seed excess

\[
 W_2(S)=\sum_{q\mid S}(\lambda(q)-1).
\]

This agrees with the sum over repeated seed bases: a prime with
\(\lambda(q)>1\) has seed valuation at least two.  It is the term
called \(W_2\) in the [transfer multiplicity decomposition](erdos1052-transfer-multiplicity-decomposition-new.md).

## A computer-assisted finite-range lemma

Set \(H=6.7\cdot10^{15}\).  The following is an explicit,
unconditional **computer-assisted** bound:

\[
 \boxed{
 W_2(S)
 \le \mathbf1_{\{a/182\ \mathrm{is\ odd}\}}
       +\frac{\log(2^a+1)}{\log H}
 < \mathbf1_{\{a/182\ \mathrm{is\ odd}\}}+0.019022(a+1).
 }
 \tag{2}
\]

The computer-assisted input is the exhaustive search of Dorais and
Klyve, which proves that there is no base-two Wieferich prime below
\(H\) other than \(1093\) and \(3511\):

> F. G. Dorais and D. Klyve, [*A Wieferich Prime Search up to
> \(6.7\times10^{15}\)*](https://cs.uwaterloo.ca/journals/JIS/VOL14/Klyve/klyve3.html),
> *Journal of Integer Sequences* **14** (2011), Article 11.9.2.

This is a finite search theorem, not an asymptotic estimate.  No claim
is made here about the coverage or status of any later searches.

Here are the elementary computations needed to specialise that search
to a plus seed:

\[
 \operatorname{ord}_{1093}(2)=364,
 \qquad v_{1093}(2^{1092}-1)=2,
\]

and

\[
 \operatorname{ord}_{3511}(2)=1755,
 \qquad v_{3511}(2^{3510}-1)=2.
\]

They can be checked deterministically, for example by the following
short integer computation (the divisor loop checks the order):

```python
for q in (1093, 3511):
    order = next(d for d in range(1, q)
                 if (q - 1) % d == 0 and pow(2, d, q) == 1)
    val, modulus = 1, q*q
    while pow(2, q - 1, modulus) == 1:
        val, modulus = val + 1, modulus*q
    print(q, order, val)
# 1093 364 2
# 3511 1755 2
```

Since an odd order cannot divide a number \(2^a+1\), \(3511\nmid S\).
The order of 1093 shows that

\[
 1093\mid S \quad\Longleftrightarrow\quad
 182\mid a\ \hbox{and}\ 364\nmid a
 \quad\Longleftrightarrow\quad a/182\ \hbox{is odd}.
 \tag{3}
\]

For the proof of (2), remove the possible 1093 contribution and write

\[
 E'=\prod_{\substack{q\mid S,\ q\ne1093}}
       q^{\lambda(q)-1}.
\]

By (1), \(E'\mid S\).  Every prime occurring in \(E'\) is a
Wieferich prime other than 1093 and 3511, hence is greater than \(H\)
by the cited exhaustive search.  Therefore

\[
 H^{W_2(S)-\mathbf1_{\{a/182\ \mathrm{is\ odd}\}}}
 \le E'\le S,
\]

which proves (2).  The displayed decimal uses
\(\log 2/\log(6.7\cdot10^{15})=0.0190211407\ldots\).

## What this does and does not control

The weighted multiplicity defect satisfies the exact factorisation

\[
 \frac{S}{\operatorname{rad}(S)}
 =\left(\prod_{q\mid S}q^{\lambda(q)-1}\right)
   \left(\prod_{q\mid S}q^{v_q(a)}\right),
 \tag{4}
\]

where the second product divides \(a\).  Thus (2) bounds the
*number* of Wieferich excess units in a finite-range sense, while (4)
relates their weighted mass to the usual repeated-factor defect.

The finite-cutoff bound (2) is linear in \(a\). A separate elementary
small/large-prime split gives the stronger unconditional asymptotic
\(W_2=O(a/\log a)=o(a)\); see
`erdos1052-seed-sublinear-multiplicity-new.md`. Neither result gives an
absolute bound for \(W_2\), and neither controls the branching term
\(B_F\) in the transfer identity

\[
 J=\omega(S)+W_2(S)+\sum_{q\in R_0}v_q(a)-M_F+B_F.
\]

Accordingly it can sharpen finite or small-support branches, but it
does not resolve the unrestricted-transfer obstruction.
