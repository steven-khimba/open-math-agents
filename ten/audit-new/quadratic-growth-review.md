# Review of `growth/quadratic.md`

## Verdict

The simplified finite proof is sound.  It avoids both the subsequence no-escape gap and the bookkeeping complexity of overlapping fixed windows.  The last-destination assignment respects simultaneous column capacity, receiver reuse is counted without duplicating physical exponents, and the constants may depend on the fixed constant in `M <= C a` as claimed.

## Loss budget

At the stopping index,

\[
 G_{j_*}\gg a,
 \qquad 2^k\asymp_C a.
\]

Every group has normalised gain at most one, so

\[
 {G_{j_*}\over9\,2^{j_*}}\gg_C1.
\]

Since a nonsingleton group of length `i` has normalised gain at most `(7/8)^i`, only `O_C(1)` rows are skipped.  The same display gives `k-j_*=O_C(1)`.

For a singleton,

\[
 G_{j+1}\le2G_j-6-\log_2E_j.
\]

Writing `z=G_{j+1}/(2G_j)` and using `1-z<=-log z`, the lower bound on the product of all normalised gains gives

\[
 \sum_{\text{singleton }j}{\log_2E_j\over G_j}=O_C(1).
\]

Visited cuts satisfy `G_jasymp_C2^j`.  The bounded skipped length extends this to skipped cuts up to constant factors.  Therefore

\[
 \sum_{j\le j_*}2^{-j}\log_2E_j=O_C(1).
\]

The two-sided bounds on `G_j`, increasing order, and a fixed backward gap `h` then correctly give

\[
 \log_2x_i\asymp_C2^i
\]

outside `O_C(1)` initial and terminal indices.

## Last actual destination

After also discarding the unique possible supplier of the simple closing prime and the `O_C(1)` rows of dyadic cost above one, the full odd part of every remaining `x_i+1` is paid inside `J` and has logarithm comparable to `2^i`.

Let `l_i` be the largest recipient index.  For fixed `l`, the product of all selected odd successor parts with `l_i=l` divides `U_l`, because their sources occur by `l`, and divides `V_l`, because all their recipients occur by `l` and simultaneous column capacity bounds their aggregate valuations.  It consequently divides `E_l=V_l-U_l`.  This proves

\[
 \sum_i2^{i-l_i}=O_C(1).
\]

Assignments with `l_i>j_*` cost at most a geometric tail, and each `l_i=i` contributes one, so only `O_C(1)` self-or-earlier cases need be discarded.  If `l_i>i`, the recipient row is necessarily repeated: its base divides `x_i+1` and is smaller than `x_i`, whereas its full power is the later, larger row.

## Reuse and multiplicity

For a used recipient `x_l=q_l^{e_l}`, let `i` be its earliest assigned source and `m_l` its number of assigned sources.  Then

\[
 e_l={\log_2x_l\over\log_2q_l}\gg_C2^{l-i},
\]

because `q_l` divides `x_i+1`.  The latest assigned source has index at least `i+m_l-1`; its term in the assignment sum is therefore

\[
 2^{h-l}\gg_C {2^{m_l}\over e_l}.
\]

Thus

\[
 \sum_l{2^{m_l}\over e_l}=O_C(1),
 \qquad \sum_lm_l=k-O_C(1).
\]

Cauchy gives

\[
 \sum_l e_l\gg_C\left(\sum_l2^{m_l/2}\right)^2\gg_Ck^2.
\]

No exponent is counted twice because the sum is indexed by physical recipient rows.  Adding unused repeated rows with multiplicity zero and applying Jensen to `2^{m/2}-1` also gives the stated refinement

\[
 \sum e_l\gg_C
 r^2\left(2^{(k-O_C(1))/(2r)}-1\right)^2.
\]

## Minor wording fixes

- In the source text, `G_jasymp_C2^j` should be typeset as `G_j \asymp_C 2^j`.
- The singleton loss uses natural logarithms for `-log z`; this only changes an absolute constant when the displayed quantities use binary logarithms.
- It would help to state explicitly that the product lower bound at the final cut bounds every prefix product of normalised gains below, because all remaining gains are at most one.  This is what supplies the lower half of `G_j \asymp_C2^j`.
