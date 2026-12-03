# Audit of the uniform multiplicity and large-core-prime bounds

Write \(a=2^t m\) with \(m\) odd, and take the normalized fixed-core balance in `seed-packet-bounds.txt`. All low-level exclusions below concern \(q\ge11e+1\), \(e\ge2\), and \(a\ge5\). In particular \(q\ge23\), so 3 and 5, when demanded, are ordinary primes and cannot be demanded twice.

## Audit of the existing bounds

The uniform \(\Omega(m)\le2e\) argument checks. With at most one odd prime \(\ell\) dividing \(m\), the neutral-packet restrictions force at least \(\lceil h/2\rceil\) charged factors for \(m=\ell^h\) and \(\ell\ne3\). For even \(t\) and \(\ell\ne5\), odd \(j\) gives \(A=2^t\ell^{j-1}\equiv\pm1\pmod5\). The \(+1\) case is covered by the \(A\equiv6\pmod{10}\) exclusion, and the \(-1\) case makes \(A+1\) composite unless \(A=4\), which is separately excluded. For \(\ell=5\) and even \(t\), \(j=1\) and every even \(j\) are charged. For odd \(t\), odd \(j\) is charged as in the original argument, including the former \(A=2\) exception for \(\ell\ge5\). For \(\ell=3\), the independent bound \(h\le e+1\) suffices. When \(m\) has at least two prime factors, the stronger bound in item 3 of the original note applies.

The odd-\(a\) and unpinned \(t\ge5\) bounds also check. In the unpinned argument the only ordinary prime \(s\equiv2\pmod3\) is the seed prime supplying 3. A multiplier 6 from an ordinary prime other than 3 can only lead to \(s\); for the small endpoints used in the chain caps, \(6p-1\not\equiv1\pmod{16}\). All rational comparisons can be replayed with `check_large_q_audit.py`.

## \(t=1\): direct bound for \(q\ge436\), exact finite check below

The seed forces 5 and hence 3. Removing their factors \((6/5)(4/3)=8/5\), the remaining primes must supply a normalized factor \(5/4\). Every remaining ordinary prime is \(1\pmod3\) and cannot be \(4\pmod5\). The cases \(a=6,10,14,18\) are immediate. For \(a=6\), the ordinary set \(\{3,5,7,13\}\) already gives abundance 2 with the seed correction. At \(a=10\), the seed contains \(5^2\). At \(a=14\), at least one of the seed primes 29 and 113 is ordinary and supplies 3 a second time. At \(a=18\), the seed prime 109 supplies 5 again unless it is the core prime, in which case the forced ordinary prime 37 together with \(\{3,5,7,13\}\) already gives abundance above 2.

For \(a\ge22\), a q-paid leaf \(2^kq^j-1\), \(j\ge1\), can have only one parity of \(k\) for each \(j\). Sum the reciprocal-chain upper increments \(2/(2^kq^j-2)\) over that parity. Their sum is bounded by \((4/3)/(q^j-1)\). Summing over \(j\) gives at most \(4q/(3(q-1)^2)\), so the entire q-paid chain factor is at most
\[
\left(1-\frac{4q}{3(q-1)^2}\right)^{-1}.
\]

Put \(H=12285/12281\), the usual chain cap summed over the odd Mersenne exponents starting at 13. The four respective bounds for the Mersenne chain contribution are

| Ordinary primes present | Mersenne chain cap |
| --- | --- |
| 7 absent | \((256/243)(512/507)H\) |
| 7 present, 13 absent | \((8/7)(224/222)(256/243)(512/507)H\) |
| 7 and 13 present, 103 absent | \((16/13)(1664/1662)(128/127)(4064/4062)H\) |
| 7, 13 and 103 present | \((16/13)(104/103)(824/822)H\) |

The caps for 31 and 127 in the first two rows follow from the same first-parent checks as in `seed-packet-bounds.txt`. If 13 is absent, any mixed parent of 7 uses another factor at least 31, since 11, 17, 19, 23 and 29 would demand 3 or 5 again. The first possible pure parent is 223. If 13 is present, 31 is ruled out by the lower product of \(7,13,31\). If 103 is absent, its possible replacement above 13 is at least 1663. A mixed parent must use either \(q\) or a child whose downward path reaches a leaf other than 7, and all such ordinary leaves are at least 127 in that case. For the 127 chain in this row, assign any common upward segment to the 7 chain. Any additional child of the first parent assigned to 127 must then reach a leaf different from 7 and 127, so a mixed multiplier cannot beat 32. The pure multipliers 2 and 8 give composites, yielding the bound at 4063. In the last row, the initial product with 127 already exceeds \(5/4\), and the first parent after 103 is at least 823.

Multiply each cap by
\[
E=(1+2^{-22})(1+436^{-2})
\left(1-\frac{4\cdot436}{3\cdot435^2}\right)^{-1}.
\]
All four results are strictly below \(5/4\), with largest approximately 1.2499949. The factors in \(E\) bound the seed correction, core correction and q-paid chains uniformly for \(q\ge436\).

For \(23\le q<436\), the standalone `check_t1_finite.py` has no archive dependency. It checks all 1,370 pairs with \(2\le e\le\lfloor(q-1)/11\rfloor\). For 1,312 pairs, an odd-prime collision follows by taking the prime divisors up to 200,000 of \(q^e+1\), checking for squares, and chasing the exact odd factors of each forced ordinary \(p+1\). This partial closure allows all unseen core factors and permits at most \(e\) recorded demands on \(q\). In the other 58 cases it uses the four Mersenne cases above, with these refinements.

- If 7 and 13 are present without 103, the bound for the first parent after 13 is \(13\min(128,2q)-1\). The pure candidates \(25,103,415\) are composite or excluded in this case. A mixed parent can use \(q\), or another ordinary child whose subtree comes from a leaf different from 7. That leaf is at least \(\min(127,2q-1)\). The bound 4063 for the next vertex owned by the 127 chain still holds because \(q\ge23\).
- If 7, 13 and 103 are present, neither 31 nor 127 is present. Assign a common upward segment to the 7 chain whenever a charged chain reaches that chain. The upward segment of 7 beginning at 103, and each remaining owned charged segment, has mixed multiplier at least \(2q\). An extra odd child is either \(q\) or has an ordinary leaf in its subtree distinct from the leaf or leaves already followed. Any such leaf is at least \(\min(8191,2q-1)\ge q\). A step that would mix with the 7 subtree is already assigned to the 7 chain.

For each retained charged start and for the segment beginning at 103 in the last case, the verifier bounds each upward chain recursively. If the mixed multiplier is at least \(2h\), it examines pure multipliers \(2,8,32,\ldots<2h\) for three levels and covers every larger multiplier by the tail factor from \(2hp-1\). It drops a candidate only if it is \(q\), violates the residue restrictions from the unique demands for 3 and 5, or is confirmed composite by a prime divisor at most 211. At depth three it applies the unrestricted tail bound \((p+1)/(p-1)\). For starts with \(k\le22\) and \(j\le3\) it multiplies the bounds on the retained starts. For the omitted starts the total excess is at most
\[
\frac{2q}{(q-1)^2}(2^{-22}+q^{-3}),
\]
by summing \(2/(2^kq^j-2)\) over \(k\ge23\) or \(j\ge4\), allowing overlaps. The result uses exact fractions and the correction \((1+2^{-22})(1+q^{-e})\). The largest corrected bound over the 58 pairs is about 1.2491170326, at \((q,e)=(71,4)\), strictly below \(5/4\).

As a separate cross-check, the independent `proofs/verify-H/table.out` from Hargrave covers all 76 primes in \([23,436)\) in the `2mod4 22 2` mode. The normalized ordinary product belongs to the search window \([2/((1+2^{-22})(1+q^{-2})),2)\). Exactly 71 searches finish with no window or capped branch. The five capped values are \(23,41,53,83,97\). For odd \(e\), the first four all have \(3\mid q^e+1\), while \(97^e+1\) contains \(7^2\). For even \(e\), let \(d=2^{v_2(e)}\). The short table gives witnesses in \(q^d+1\), which divides \(q^e+1\).

| Core prime | Forcing divisor by \(d\) |
| --- | --- |
| 23 | \(d=2\) gives 5 |
| 41 | \(d=2\) gives 29 |
| 53 | \(d=2\) gives 5 and \(d=4\) gives 17 |
| 83 | \(d=2\) gives 5 and \(d=4\) gives 17 |
| 97 | \(d=2\) gives 5, \(d=4\) gives 233, and \(d=8\) gives 17 |

Divisor 5 duplicates the seed demand directly. The other witnesses are ordinary primes congruent to 2 modulo 3, so their shifts duplicate the demand for 3.

## \(t=2,3,4\)

For \(t=2\), the seed demands 17 from \(F_2=17\), and \(9\mid18\). For \(t=3\), the seed contains \(F_3=257\). Unless \(q=43\) or \(257\), the two paths \(257\to3\) and \(257\to43\to11\to3\) collide. If \(q=43\), then \(e=2,3\). At \(e=2\), \(25\mid43^2+1\); at \(e=3\), \(11\mid43^3+1\) supplies 3 through \(11+1\), as does the ordinary 257 through \(257+1\).

If \(q=257\), then \(e\le23\). Odd \(e\) inherits \(257+1\), which gives the same duplicate path to 3 internally. Even \(e\) has \(s=v_2(e)\in\{1,2,3,4\}\). The respective prime divisors \(5,17,1601,25409\) of \(257^{2^s}+1\) are all \(2\pmod3\). Since \((257^e+1)/2\equiv1\pmod3\) and its ordinary prime factors are distinct, one such divisor requires a second, giving two suppliers of 3. The four primality and modular divisibility claims are checked by the script.

For \(t=4\), \(F_4\) forces \(q=65537\) since otherwise the seed demands the ordinary 65537, with \(9\mid65538\). Odd \(e\) then inherits \(65538\) and is impossible. The independent Hargrave verifier `verify-thmC/zsearch.py` completed both `65537 --alist 16 --eap 0,2,2` and `65537 --aap 16,32,48 --eap 0,2,2` on this audit, in 80 and 11,759 nodes respectively, with no solutions and no unresolved branches. This last step is computer-assisted and is not a Lean theorem discharging `PhantomFree 65537 4`.

The raw archived searches were audited against the [Hargrave version 5 bundle](https://doi.org/10.5281/zenodo.24713536). The version 6 statement documents the remaining hypotheses of Theorem C. [Hargrave archive, all versions](https://doi.org/10.5281/zenodo.24709184)

Run `python3 check_t1_finite.py` from this directory for the standalone \(t=1\) exclusion below 436. Run `python3 check_large_q_audit.py` for the other exact arithmetic checks. Its optional `--table PATH` validates coverage in an archived or regenerated `proofs/verify-H/table.out`, which can be regenerated with `python3 table.py 0 1` from `proofs/verify-H`. For the computer-assisted \(t=4\) exclusion, run the two commands above with `python3 zsearch.py` from `proofs/verify-thmC`.
