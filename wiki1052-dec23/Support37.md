# A bounded number of paid targets controls all end powers

Use the [maximal odd chains](Gaps32.md) from the
[chain decomposition of lania980 with OpenAI Codex](https://gist.github.com/lania980/9a48976afd8a1b3933863102d2422960#file-unitary-md).
For a unitary perfect n let a be the exponent of two, Y=2^a+1
and A=log Y. All logs are binary. Index the odd chains by their
end primes p and write

    y_p = p^e_p = 1+2^h_p (x_p−1),     H_p = log y_p,
    t_p = ν₂(x_p+1),                   R = Σ_p log p.

The head is x_p and the number of steps is h_p. Call a head paid
if (x_p+1)/2 is composite. Let T be the set of all odd primes
dividing x_p+1 for at least one paid head. Assume |T|≤M. The primes
in T may vary with n.

**Unconditionally**, the sum of the log end powers satisfies

    Σ_p H_p ≤ 2^M (2A+2a+1+log(8(M+1))).                          (1)

**Under the inputs of [Odd37](Odd37.md)**, for each fixed M and
ε>0 there is η>0 such that in all sufficiently large solutions
with |T|≤M,

    H_p ≥ εa   implies   log p ≥ ηa.                              (2)

In particular every fixed odd prime occurring as an end has
exponent o(a) along any such unbounded sequence. More generally,
if the exponent of an end tends to infinity, then H_p=o(a).
This conclusion concerns end powers only. The conditional argument
uses rational abc and the rational-point truncated Vojta input
through Odd37, including its written model argument. It does
not assume tightness of the end radical or any prime density
estimate. Neither statement rules out unbounded a.

## Exact cuts

Telescoping the chain ratios gives

    Y ∏_p (x_p+1)_odd = ∏_p y_p,        Σ_p (h_p+t_p)=a+1.        (3)

Here the subscript odd removes powers of two. In particular T
consists of end primes. Each unpaid head other than 3 has form
2q−1 for an odd prime q. By (3) the prime q has an end and its
exponent is at least two, since otherwise q would be a predecessor
of that head. Only one such head can send a copy to q. Thus for
each p outside T all copies, apart from at most one when e_p≥2,
come from Y. It follows that

    Σ_{p∉T} H_p ≤ 2A.                                             (4)

Treat the copies in (3) as payments to the indicated end primes.
For any nonempty finite set F of odd chains, let I be the product
of copies paid from outside F into F, including copies from Y.
Let O be the product of odd copies paid out of F to other ends,
and d=Σ_{p∈F}(h_p+t_p). Internal payments cancel to give

    1 < P = ∏_{p∈F} 2^h_p (x_p+1)/y_p = 2^d O/I < 2.

The upper bound is strict because the even singleton was omitted.
In particular P−1≥1/I. On the other hand each chain ratio is
less than (x_p+1)/(x_p−1), so

    P−1 ≤ 2(1−1/P) ≤ 4 Σ_{p∈F} 1/(x_p+1)
        ≤ 4 |F| 2^(−min_{p∈F}(H_p−h_p)).

Consequently

    min_{p∈F}(H_p−h_p) − log(4|F|) ≤ log I
        < d + log O ≤ d + Σ_{p∉F} H_p.                           (5)

Order T by decreasing H, using indices 1 through m=|T|.
Apply (5) to the first j entries, with h_p≤a and d≤a+1.
By (4),

    H_j ≤ Σ_{i=j+1}^m H_i + U,
    U = 2A+2a+1+log(8(M+1)).

Summing backwards yields Σ_{p∈T} H_p ≤ (2^m−1)U. Combining with
(4) proves (1), including m=0. In particular a tends to infinity
when n does, since bounded a bounds the number and size of all ends
and hence of every block.

## A finite set of descendants

Now take an unbounded sequence with M fixed. By (1), R=O_M(a).
Rational abc on 2^a+1 gives a≤2 log rad(Y)+O(1)≤2R+O(1), so
R and a are comparable. Suppose (2) fails. Along a subsequence
there is an end r with H_r≥εa but log r=o(a). Work with limits
along a nonprincipal ultrafilter on this subsequence, identifying
two sequences of end primes when they agree along the ultrafilter.
All the bounded lists below may equally be fixed by successive
subsequences.

For a chain p write λ_p=lim H_p/a. The first assertion of
[Odd37](Odd37.md#application-along-a-path), applied with ancestor
r, implies

    (h_p+t_p)/a → 0                                              (6)

at every fixed finite distance along odd payments from r,
including r itself. These distances refer to the chain graph
in (3). For any reached p with λ_p>0, the log of its odd output
divided by a tends to λ_p, since

    log (x_p+1)_odd = H_p−h_p−t_p+log(2^h_p(x_p+1)/y_p).

Starting at r, keep every outgoing payment with positive limiting
log divided by a, counting all copies to the same prime together.
The recipient has positive full rate by (3). At a paid row all
recipients lie in T, which has at most M entries after indexing
them in increasing order and fixing its size. At an unpaid row
of positive full rate the head cannot be 3 by (6). Its single
payment is a prime q with lim (log q)/a=λ_p, and e_q≥2. Thus

    λ_q ≥ 2λ_p.

All reached rates are bounded by (1). From any particular starting
row of positive full rate a run of unpaid rows therefore has finite
length. Every such run starts at r or at one of at most M targets
of paid rows. Each unpaid row has only one successor. Hence the
set F reached by the retained payments, including r, is finite,
even allowing repeated visits to its members.

Realise F simultaneously in the actual finite graphs. Every row
of F has at most max(1,M) odd recipients. Every payment from F
to its complement has vanishing normalised log, since otherwise
one of the finitely many indexed choices gives a further retained
edge. Therefore log O=o(a). By (6), d=o(a) as well. The inequality log I < d + log O
gives log I=o(a), whereas the lower bound is at
least (min_{p∈F} λ_p+o(1))a. The minimum is positive. This
contradiction proves (2).
