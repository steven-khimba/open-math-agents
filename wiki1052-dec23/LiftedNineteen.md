# The lifted branch at nineteen

Assume the exceptional branch of [ClosedThree](ClosedThree.md). Thus

* \(e=19\) and \(a=pq\) for primes \(37\leq p<q\)
* \(q\) is a proper factor of \(F_p=(2^p+1)/3\)
* the group at \(q\) pays six copies of 3
* the groups at \(p\) and \(pq\) together pay seven copies of 3

This note gives two further necessary conditions. They do not yet exclude the
branch.

## The mantissa windows

Put

\[
 x=2^{-p},\qquad y=2^{-q},\qquad
 C={2q/3\over 2^m}\in[1,2),
 \qquad m=\left\lfloor\log _2(2q/3)\right\rfloor .
\]

If the group at \(p\) pays \(j\) copies of 3, the group at \(pq\)
pays \(7-j\). Their assigned root products are

\[
 R_p=qF_p,
 \qquad
 R_{pq}={\Phi_{2pq}(2)\over q}
 ={3(2^{pq}+1)\over q(2^p+1)(2^q+1)}.
\]

Consequently their abundances have the exact forms

\[
 A_p={2^u3^j\over C(1+x)},
 \qquad
 A_{pq}=2^v3^{7-j}C\,{(1+x)(1+y)\over1+xy}
\]

for integers \(u,v\). Cancellation and the fact that every subproduct of
the total abundance 2 is below 2 fix the dyadic power and give

\[
 A_pA_{pq}={2187\over2048}{1+y\over1+xy}=:T<1.068.
\]

Both factors are at least one. Hence each is at most \(T\). In
particular, for some integer \(u\),

\[
 {2^u3^j\over T(1+x)}\leq C\leq
 {2^u3^j\over1+x}.                                      \tag{1}
\]

Ignoring the displacement of less than \(2^{-36}\), (1) leaves the
following single interval for each \(j\).

| \(j\) | necessary limiting interval for \(C\) |
|---:|---:|
| 0 | \([4096/2187,2)\) |
| 1 | \([1024/729,3/2]\) |
| 2 | \([256/243,9/8]\) |
| 3 | \([128/81,27/16]\) |
| 4 | \([32/27,81/64]\) |
| 5 | \([16/9,243/128]\) |
| 6 | \([4/3,729/512]\) |
| 7 | \([1,2187/2048]\) |

At \(j=7\) the dyadic normalisation initially permits a second interval
within \(O(2^{-p})\) of 2. It is empty. Indeed, put

\[
 c={(1+x)(1+y)\over1+xy}.
\]

The second interval requires \(C\geq2/c\), and hence

\[
 0<2-C<2(c-1)<2(x+y)\leq {5\over2}x.
\]

On the other hand \(C=q/(3\cdot2^{m-1})\), so discreteness gives

\[
 2-C\geq {1\over3\cdot2^{m-1}}\geq {1\over q}
 >{3\over2^p+1}>{5\over2}2^{-p}.
\]

Here the strict middle inequality uses the assumption that \(q\) is a
proper factor of \(F_p\). This is a contradiction. Thus the displayed
eight windows are exhaustive after applying the exact correction in (1).

The result is useful computationally. A proposed lifted factor \(q\) now
determines the only possible value of \(j\) from the binary mantissa of
\(2q/3\), apart from endpoints separated by less than \(2^{-36}\).

## What a zero budget forces

Every prime divisor of \(F_p\), including \(q\), has order \(2p\) for
the base 2. Write

\[
 q=2kp+1.
\]

The quadratic supplement for 2 shows that an exact-order prime here is
\(1\) or \(3\) modulo 8. Equivalently

\[
 k\equiv0\pmod4
 \quad\hbox{or}\quad
 k\equiv p\pmod4.                                      \tag{2}
\]

There is a stronger statement when one of the two groups pays no copy of
3. A root power congruent to 2 modulo 3 pays 3 directly. A root power
congruent to 3 modulo 8 and 1 modulo 3 has successor \(4U\) with
\(U\equiv2\pmod3\). One of its child powers is therefore 2 modulo 3 and
pays 3 on its next edge. Unique supply keeps these charges inside the same
group. Thus every root of a zero-budget group is 1 modulo 24.

The root products satisfy

\[
 R_p\equiv3q\pmod8,
 \qquad R_p\equiv pq\pmod3,
\]

and

\[
 R_{pq}\equiv3q\pmod8,
 \qquad R_{pq}\equiv q\pmod3.
\]

It follows that

* if the \(p\)-group has budget zero, then \(q\equiv3\pmod8\),
  \(pq\equiv1\pmod3\), and \(C>4096/2187-O(2^{-p})\)
* if the \(pq\)-group has budget zero, then \(q\equiv19\pmod{24}\)
  and \(C<2187/2048\)

Combining the second alternative with (2) gives

\[
 k\equiv0\pmod3,
 \qquad k\equiv p\pmod4.
\]

In particular

\[
 q\geq6p+1 \quad\hbox{if }p\equiv3\pmod4,
 \qquad
 q\geq18p+1 \quad\hbox{if }p\equiv1\pmod4.             \tag{3}
\]

For a zero-budget \(p\)-group the corresponding residue classes are

| \(p\bmod12\) | \(k\bmod12\) |
|---:|---:|
| 1 | 9 |
| 5 | 1 |
| 7 | 3 |
| 11 | 7 |

Let \(w=v_q(F_p)\). The root power at \(q\) in the \(p\)-group is
\(q^{w+1}\). A zero budget makes it 1 modulo 8. Since \(q\equiv3\pmod8\),
this forces

\[
 w\text{ odd}.                                         \tag{4}
\]

Unless \(q\) is a base-2 Wieferich prime, \(w=1\). Then the root is
\(q^2\), so no prime already in the closed tree may divide \(q^2+1\).
The non-vacuous residue exclusions are

\[
\begin{aligned}
q&\not\equiv2,3 &&\pmod5,\\
q&\not\equiv5,8 &&\pmod{13},\\
q&\not\equiv115,274 &&\pmod{389},\\
q&\not\equiv12323,89594 &&\pmod{101917}.
\end{aligned}                                           \tag{5}
\]

For the safe-prime subcase \(q=2p+1\), a zero-budget \(p\)-group
therefore requires \(p\equiv5\pmod{12}\), the high mantissa window for
\(C\), and, in the non-Wieferich case,

\[
p\equiv4\pmod5,
\quad p\not\equiv2,10\pmod{13},
\quad p\not\equiv57,331\pmod{389},
\quad p\not\equiv6161,95755\pmod{101917}.
\]

These conditions turn the remaining lifted case into a sparse arithmetic
search. They do not prove that the branch is empty because a group may pay
a positive number of copies of 3 and the factor \(q\) need not be the safe
prime \(2p+1\).

Run `python3 check_lifted_nineteen.py` for the exact limiting windows and
the square roots of minus one used in (5).

