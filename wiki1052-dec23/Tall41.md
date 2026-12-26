# Two superpolynomial prime factors at almost every seed by weight

Use [TwoChildren41](TwoChildren41.md) and its notation with binary
logs. Let a=ν₂(n) tend to infinity through unitary perfect numbers.
Let E=max(0,log n−3a). There is **no bound on active heads**.
All weights below are log M_q with M_q the q-part of Y=2^a+1.

* If E=o(√(a log log a)), for every fixed C>0, all but o(a)
  weight lies at seeds q whose full block X_q has X_q+1 divisible
  by at least two distinct simple primes p with 2^j_p ≥ a^C.
  Thus the smaller of the two largest such powers grows faster
  than every fixed power of a in this weighted sense.
* If E=O(√(a/log a)), the same holds with the simultaneous
  requirements, for arbitrary positive f(a) tending to infinity,

      j_p ≥ (log a)²/f(a),       log d_p ≤ j_p f(a)/log a,

  where p+1=d_p 2^j_p with odd d_p. In particular with
  f(a)=√(log a), both primes have at least (log a)^(3/2)
  bits and the odd parts of their successors have log size
  at most 1/√(log a) times their binary valuations.

This proposed deduction uses elementary counting and the
[one-child estimate](VariableBranching.md). It does not assert
that the selected primes are Mersenne primes.

## More precise coefficient costs

Put W=E+√(a/log a). In the accounting of TwoChildren41 one has

    |P| + D + log R ≪ W.                                           (1)

Indeed d_p=1 forces p=2^j_p−1 prime, so j_p is prime.
Indices ≤√(a log a) number O(√(a/log a)) by the elementary
prime counting bound, and larger ones obey the same count
since their sum is at most a+1. The proof of (2) there now
gives (1) with this sharper argument for d_p=1.

Initially select simple children with j_p≥3. Next discard those
with j_p<T for 3≤T≤(log a)². Their summed log p is

    ≪ W (1+T/log a).

Indeed the portion log d_p costs at most D. For d_p≥a^(1/4)
there are at most 4D/log a indices, each costing at most T
in j_p. For smaller d_p the pair (d_p,j_p) determines p, so
these indices cost O(a^(1/4) T²)=o(W) in total. Discard also
children with j_p<L log d_p, for L≥0, at cost ≤(1+L)D.

Absorb all discarded primes into the corresponding C_q. By
the proof of (3) there, the cumulative coefficient cost is

    Σ_q (log C_q + log w_q) + Σ_selected (1+log d_p)
         ≪ W (1+T/log a+L) =: V,                                 (2)

where V denotes the right-hand expression without a constant.
There are O(W) seeds even before the discards, by the original
coefficient bound with threshold three using (1) and C_q≥2.

## The two ranges

For the first assertion take T=max(3,C log a) and L=0. Then
V=o(√(a log log a)). The entire large-order progression proof
of TwoChildren41 applies verbatim since it uses only that
coefficient bound, not that T is constant. Rows with zero
or one surviving child therefore have weight o(a).

For the second assertion take T=max(3,(log a)²/f(a)) and
L=(log a)/f(a). Then W=O(√(a/log a)) and V=o(W log a).
Rows with no surviving children cost O(V). On the rows with
one survivor take H_q=2+log(C_q w_q d_p). The one-child
bound (4) there with b=a gives

    Σ log M_q ≪ Σ H_q + √a Σ √H_q
              ≪ V + √(a W V) = o(a)

by Cauchy–Schwarz. This proves both simultaneous constraints.
Since a simple child with j_p≥3 does not divide Y, its unique
copy is used by just one supplier. The pairs can therefore be
taken disjoint across the qualifying rows.

## Separation at the same time

In the second range take f(a)=√(log a). Apart from another o(a)
weight one can select two surviving primes whose valuations j₁,j₂
satisfy

    |u j₁ − v j₂| > √(log a)     for all 1≤u,v≤K,

where K=floor(log log log a) (replace by one if smaller).
To see this suppose no such pair exists on a row. Pick any
surviving reference j₁. For every other survivor choose 1≤u,v≤K
with |u j₁−v j_i|≤√(log a). Then each j_i is within √(log a)
of an integral multiple c_i of x=j₁/K!, with c_i≤K·K!.
The reference itself uses c₁=K!. Use
[AggregateSpacing (3)–(4)](AggregateSpacing.md#one-row-with-arbitrary-arity)
with P=M_q and these survivors only, absorbing discarded factors
as above. In its notation the summed A is O(W√(log a)), the
summed C is O(W K·K!), and the summed J is O(W√(log a))
since the number of survivors is O(W) and K·K!=(log a)^o(1).
Thus the summed valuations are at most

    O(W√(log a) + √(a W² K·K! √(log a))) = o(a).

Adding the coefficients still gives o(a) weight. This argument
retains the simultaneous size and odd-part restrictions and lets
the forbidden small multipliers grow, albeit slowly.
