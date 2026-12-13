# A cubic penalty for a large binary cost

Let B=2^a be the full binary power of an even unitary perfect n>6,
s=B+1. For every odd full row X of cost t=v₂(X+1), one has

    8n > B · 2^(3t).

Moreover if deleting a single odd row leaves a nonempty cut of
defect d, then either that row belongs to a prime dividing s or

    8n d³ > B⁴.

These are elementary. For instance, for n≤K B³ the largest cost
is at most 2a/3 + log₂(8K)/3, and a final deletion of defect
less than (B/(8K))^(1/3) has to remove a seed row.

## Path calculation

The unitary product gives s dividing n/B and total odd cost a+1.
With just one odd row X the product gives (B−1)(X−1)=2,
so n=6, excluded here. Otherwise t≤a.
A seed prime cannot be 7 mod 8 since 2 would have odd order
modulo that prime. Its full row thus costs at most two, and
8n≥8Bs suffices for t≤2 when B≥8. For B≤4 use t≤a
and n≥3Bs since n/B is composite and s is then prime.

For a nonseed repeated row p^e of cost t with e even, t=1.
For e odd and at least three, b=2^t divides p+1 and
8n≥8Bs p³>B b³. For any repeated nonseed row the
[deletion identity](erdos1052-h2-reverse-cuts-2026-12-13.md)
gives d=(s+p^e)/2^t ≥ (s+p²)/(2p) ≥ √s.
Since n≥Bs p², this already suffices when p≥B^(1/4).
For smaller p use d≥s/(2p), giving 8n d³≥B s⁴/p>B⁴.

Now take a simple nonseed row p=bD−1, b=2^t, h=B/b.
Follow its unique odd supplier upwards, continuing whenever the
supplier is itself simple and nonseed. Each step multiplies by
an even m≥2 and subtracts one, so the powers increase strictly.
At every positive depth the resulting row has the form

    X=Cp−K,   0<K<C,

by iterating (C,K) ↦ (mC,mK+1) from (1,0). With g=gcd(X,s),

    g divides CD s − h X = CD + h(C+K) < C(D+2h).

The portion X/g must occur in addition to s and p in n/B.
Hence, using p≥3bD/4 and X/C>p−1≥bD/2,

    n ≥ Bs p X/g > 3 Bs b² D² / (8(D+2h)) > B b³/8,

since D+2h≤3hD² and s>B. Also d=(s+p)/b=h+D,
so b>B/d, proving the second assertion.

If the path terminates at a simple seed then X=g, which implies
bD/2 < D+2h. In particular b≥4 implies b²<8B.
A cost t≥(a+3)/2 therefore forces a repeated supplier somewhere
on this path. This does not control solutions with many small costs.

The exact check experiments/h2_dominant_path.py covers 15 positive
path depths across the five known examples.
