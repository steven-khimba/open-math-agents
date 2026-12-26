# A geometric lower bound on the remaining payments

Use [GlobalResonance](GlobalResonance.md) notation. In a unitary
perfect number n put a=ν₂(n) and list the m odd full powers X_i
in decreasing order of t_i=ν₂(X_i+1). Take a spanning tree from
2 containing every edge from 2 and put I_i=X_i divided by the
payment from its tree parent. Write J=Σ log I_i with binary logs.

**For every 1≤k≤m**, put R_k=Σ_{i>k} t_i. Then

    t_k ≤ R_k + 2J + log k + 4,
    R_k ≥ (a+1)/2^k − 2J − log k − 4.                            (1)

This improves the factorial tail bound in GlobalResonance. In
particular if J=o(a), the lower limiting shares outside the largest
one, two and three payments are at least 1/2, 1/4 and 1/8.
This applies when the odd part is squarefree, and also whenever
log n=3a+o(a) by the size calculation in GlobalResonance.
There is no restriction on the number of paths.

## The cut identity

Let A be the union of the odd parts of the k tree paths from
2 to the first k vertices. Write T=Σ_A t_i, F=2^a+1.
Let B multiply odd payments into A from odd vertices outside A.
Let D multiply odd payments from A to its odd complement together
with payments from 2 to that complement. Then

    F B ∏_A (1+1/X_i) = 2^T D.

Indeed multiply the successor identities on A, cancelling
internal payments and including F. Since no tree edge enters
A from the odd complement, B≤2^J. In particular

    0 < 2^T D − 2^a B = B + FB (∏_A (1+1/X_i) − 1).             (2)

The left side is an integer multiple of 2^min(a,T).

## Bounding the same difference from above

On any of the paths, an odd parent p of q has

    X_p ≥ (3/4)(X_p+1) ≥ (3/2) X_q / I_q.

Starting at a selected endpoint i, we have X_i≥(3/4)2^t_i.
At distance h upwards on the path the reciprocal is therefore
at most (4/3) 2^(J−t_i) (2/3)^h. Sum the geometric series and
then sum over paths, allowing overlap. This gives

    Σ_A 1/X_i ≤ 4k 2^(J−t_k).

The abundance product on A is at most two, and its excess over
one is at most twice the reciprocal sum by taking the reciprocal
product. Since F≤(3/2)2^a and t_k≤a+1, the right side of (2)
is at most 14k 2^(a+2J−t_k). Comparison with the lower bound,
using a−min(a,T)≤R_k, proves the first part of (1). Finally
R_{i−1}≤2R_i+2J+log k+4 for every i≤k, so iteration from
R_0=a+1 gives the second part.

The proof also gives a local version. Use log B in place of
one J and the maximum of Σ log I_q along any selected path
in place of the other J. One may replace R_k in the first
bound by max(0,a−T). Thus a long common ancestry carrying
substantial binary weight tightens the restriction.

[Exact controls](check_return_tail.py) and [output](return_tail.log).
