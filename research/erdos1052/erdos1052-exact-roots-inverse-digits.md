# Inverse binary digits separate repeated exact seed matches

Consider two exact seed products on the same collection of $s\ge2$ pure unary prime paths, with the same odd factor $D>1$ and the same offset between the binary exponent and the sum of path costs. Suppose all paths advance between the matches. If $s$ is even, then at least two of the paths must advance by arbitrarily many steps as the matched root primes tend to infinity. In particular with two paths, a bound on the step count of either path bounds the smaller initial root. This permits sparse matches and places no restriction on the lengths of paths between their starting vertices and the first match.

## The inverse of an odd integer forces an even gap

Let $J>1$ be odd. Write $h=\operatorname{ord}_J(2)$, $B=(2^h-1)/J$ and $C=2^h-1-B$. In the 2-adic digits of $J^{-1}$, the lowest block of $h$ bits is $C+1$ and all higher blocks are $C$. Indeed

\[
 C+1+C\sum_{k\ge1}2^{kh}=1+\frac{C}{1-2^h}=J^{-1}.
\]

The block $C$ is even, its highest bit is one, and its lowest one is at $e=v_2(J-1)$. If $e$ is even, the first two ones in the lowest block, at positions $0,e$, have an even gap. If $e$ is odd, the highest one of the lowest block is at $h-1$ and the lowest one of the next is at $h+e$. These consecutive ones have the even gap $e+1$. Thus among the first $2h$ bits of $J^{-1}$ there are consecutive ones separated by an even number of positions.

In contrast, once an ascending pure unary prime path starts at a prime $1\bmod3$ above three, all its vertices are $1\bmod3$ and every step cost is odd. This follows by reducing $p'=2^u p-1$ modulo three. If a segment of that path gives $p'=2^U p-A$, the ones of its positive offset $A$ mark each subtraction, measured from the end of the segment. Differences between successive marked positions are therefore odd. This applies to every sufficiently late segment of an infinite pure prime path. If $p'$ divides a binary seed $2^{a'}+1$, its cost $v_2(p'+1)$ is also at most two: a prime $7\bmod8$ has odd order for two. Hence the final step cost of a late segment ending at such a root is one.

## Exact comparison across any even number of paths

Write the consecutive matched products as

\[
 D\prod_i p_i=2^a+1,\qquad D\prod_i p_i'=2^{a'}+1,\qquad
 p_i'=2^{U_i}p_i-A_i,\qquad a'=a+\sum_i U_i .
\]

Put $M=\min_i U_i$. Reduction modulo $2^M$ gives $D\prod_i A_i\equiv(-1)^s\pmod{2^M}$. Take $s$ even and distinguish any one path $j$. For every other offset $A_i$, initially keep only its constant one. Equivalently, choose a prefix $P_i$ consisting of its lowest one. Suppose some more low ones have been kept, and let $P=\prod_{i\ne j}P_i$ and $J=DP$. If $M\ge2\operatorname{ord}_J(2)$, then there must be a further one among those $s-1$ offsets below that bit cutoff. Otherwise $A_j$ agrees with $J^{-1}$ through the cutoff and would have an even gap. Append the next one of one of the relevant offsets. Its position is below $2\operatorname{ord}_J(2)\le2DP$.

If the $s-1$ selected paths each take at most $L$ steps, at most $N=(s-1)(L-1)$ extra ones can be appended. Define $T_0=1$ and $T_{i+1}=T_i(1+2^{2DT_i})$. After $i$ appends one has $P\le T_i$, since increasing one positive prefix by at most $2^{2DP}$ multiplies it by at most $1+2^{2DP}$. Thus $M\ge2DT_N$ would force more than $N$ appends, a contradiction. This proves an explicit bound for $M$ if all but one of the paths have bounded step counts. The [first-step bound for exact products](erdos1052-two-root-spacing.md#spacing-for-more-than-two-exact-roots) gives

\[
 M>\log_2\left(\frac{D\prod_i p_i}{\max_i p_i}\right).
\]

Consequently, in a sequence of such comparisons with growing initial primes, for every fixed $L$ at least two paths must advance by more than $L$ steps eventually. The argument still applies if the distinguished path changes between comparisons. The even sign comes from the exact product, and is essential to this inverse-digit obstruction.

## A linear bound on the product of step counts

For any $s$, let $h=\operatorname{ord}_D(2)$ and let $\ell_i$ be the step count on path $i$. Use the above blocks $B,C$ with $J=D$. For odd $s$, the 2-adic inverse with negative sign has every block equal to $B$, since $-D^{-1}=B/(1-2^h)$. For even $s$, all complete blocks other than the lowest contribute the weight of $C$. Binary carrying can only reduce the number of ones, so $s_2(\prod_i A_i)\le\prod_i\ell_i$. Truncating to $M$ bits then gives

\[
 \prod_i\ell_i\ge
 \begin{cases}
  \max(0,\lfloor M/h\rfloor-1)\,s_2(C),&s\text{ even},\\
  \lfloor M/h\rfloor\,s_2(B),&s\text{ odd}.
 \end{cases}
\]

At fixed $D>1$ the lower bound is linear in $M$, improving the logarithmic-loss digit bound for the product of step counts. For odd $s$ and $D=1$ the residue is simply $-1$ and the lower bound is $M$.

## Short exact thresholds for two paths

For a late path ending at a seed root, the second lowest one of an offset, if present, is at position one. The following replay bounds the offset of one path recursively. If the inverse of $D$ times the current prefix has an even gap within its first $K$ bits, the offset must have another one below $K$. Its position must also be an odd distance from the last mark. Tested at fixed $D$, the resulting finite tree excludes every path with at most thirteen steps once $M$ is at least the recorded threshold. The proof that every full prefix branches only over this list uses the exact root congruence, so the checks have no cutoff on the other path's step count.

```python
BITS = 160
MODULUS = 1 << BITS

def first_even_gap(denominator):
    digits = pow(denominator, -1, MODULUS)
    last = None
    while digits:
        position = (digits & -digits).bit_length() - 1
        if last is not None and (position-last) % 2 == 0:
            return position + 1
        last = position
        digits &= digits - 1
    raise AssertionError(denominator)

for J in range(3, 1000, 2):
    value, period = 2 % J, 1
    while value != 1:
        value = 2*value % J
        period += 1
    block_size = 1 << period
    block = block_size - 1 - (block_size-1)//J
    inverse = pow(J, -1, block_size**2)
    assert inverse == block + 1 + block_size*block
    marks = [i for i in range(2*period) if inverse >> i & 1]
    assert any((y-x) % 2 == 0 for x, y in zip(marks, marks[1:]))

for D, expected in ((5, 111), (9, 116), (13, 106), (17, 126), (21, 108), (25, 144)):
    threshold = first_even_gap(D)
    prefixes = [(3, 1)]
    for steps in range(2, 14):
        next_prefixes = []
        for prefix, last in prefixes:
            cutoff = first_even_gap(D*prefix)
            threshold = max(threshold, cutoff)
            if steps < 13:
                next_prefixes.extend((prefix + (1 << bit), bit)
                                     for bit in range(last+1, cutoff, 2))
        prefixes = next_prefixes
    assert threshold == expected
    print(D, threshold)
```
