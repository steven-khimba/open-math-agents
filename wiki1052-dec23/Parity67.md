# A parity obstruction on every short-leg input

Under [Distance66](Distance66.md) let a short-leg row extra U
have positive height h, with preceding extra mass p and following
mass s, so p+h+s=w. For each fixed positive integer n,

    w ≤ n(c+w−h)+p+|1/2+p−nh|.                         (1)

Write B for the selected payment entering the row. The row is
on the ascent from the half band since earlier extras have
negligible total. Hence ht B=1/2+p. Compose before and from
this row, including the marked row in the second part:

    m₀ B=I₀ z+S₀,       m₁ r=U I₁ B+S₁,
    I=I₀ U I₁,           S=S₀ U I₁+m₀ S₁.

Here m=m₀m₁ and m₁ has negligible height. The prefix is
nonempty because the descending entry fills the first target.
Both offsets are odd, m₀ is even, ht S₀≤c+p and ht S₁≤s
by the additive expansions. Moreover ht S=c+w by
T'z=mT+V S, where V=P Q has height 1/2−w, z has height
1/2+c and T,T' are small.

Because B and U are powers of the same odd prime, B/Uⁿ=L/J
in lowest terms has odd numerator and denominator with maximum
height |1/2+p−nh|. The exact identity

    I₀ V S=T' m₀ B−T' S₀−I₀ m T

after multiplication by J(S₀ I₁)ⁿ and reduction modulo S
shows that S divides

    T' m₀ L (−m₀ S₁)ⁿ − J(T' S₀+I₀ m T)(S₀ I₁)ⁿ.       (2)

The first term is even and the second odd. Its absolute value
has upper height at most c+p+n(c+p+s)+|1/2+p−nh|.
Comparison with c+w proves (1).

For h=w dyadic choose n=1/(2w), giving c≥2w². When w>x,
Distance66 therefore forces c≥w. At w=1/4, [Cube66](Cube66.md)
gives x=w and c=0. Taking n=2 yields w≤4(w−h)+2p≤6(w−h).
Thus h≤5/24. The short leg cannot carry the single quarter
jump, so the long leg must, with both b,d≥1/20.
