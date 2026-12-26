# A quantitative size penalty through six paths

Write a=ν₂(n), L=log₂ n and k=log₂ a. Using the computer-assisted
[SixFermat reduction](SixFermat.md), for sufficiently large
unitary perfect numbers covered by at most six canonical paths,

    L ≫ a (log₂ a)^(1/3).

If only one growing top is outside the binary recipients on an
extracted sequence, then L ≫ a log₂ a there. This strengthens
[SixSize](SixSize.md). No geometric hypothesis is needed.

## Three inequalities

If the first assertion fails, take a sequence where L/(a k^(1/3))
tends to zero. Extract as in SixFermat. The following argument
works on any such extraction. Write P=p^e, H=log₂ P and list the
one or two growing tops without binary payment as X≥Y₀, taking
Y₀=1 for a missing second top. Use U=log₂ X, V=log₂ Y₀. Let
A be the fixed contribution of small heads to these growing
tops and N the fixed contribution of C to bounded tops. Then

    N X Y₀ = A D,           D ≡ 1 mod 2^(k−10),
    2^t P N X Y₀ = A (2^a + 1 + (2^t−1)p^g),
    H + U + V = a + O(1).

Here A,N are coprime, A≡1 and N≡2 modulo 3 by the reasoning in
[SixPeriodic](SixPeriodic.md), applied to the product. In particular
N>1. Constants may depend on fixed data on this extraction.

For a growing ordinary top T of log height J, any integer
1≤b≤J/2 gives

    T ≡ −W_T mod 2^b,      W_T = ∑ 2^i,       0≤i<b,

where the markers i are cumulative reverse costs starting at zero.
There are m_T≤2L/J markers, since each corresponding row has
height at least J−i. This follows by reversing the steps
T ↦ (T+1)/2^u until cumulative cost reaches b. The head is
bounded, so that much cost is available.

**Shared prime.** We have H≥2(k+2) since e≥2 and p≡1 modulo 4a.
As P≡1 modulo 2^k the first k markers occur at 0,…,k−1.
Consequently

    L ≥ k H/2.                                                   (1)

We may therefore suppose H<a/4, so U≥a/3 for large a.

**Largest remaining top.** Set b=⌊U/2⌋ and replace X by −W_X
in the second identity. The positive integer

    2^t P N Y₀ W_X + A (1+(2^t−1)p^g)

is divisible by 2^b. Expand the coefficients in binary. There
are O((H+V)m_X) individual powers of two, including a bit at
zero. Carrying this bit up to position at least b needs at least
b merges, each reducing the number of terms by one. Thus

    L ≫ a²/(H+V).                                                (2)

**Two remaining tops.** If V≥2k, take b=k−10. Then

    N W_X W_Y₀ ≡ A mod 2^b.

To handle the subtraction, fix c with 2^c>A and truncate each W
to its bottom c bits. Their truncated product times N is positive,
congruent to A modulo 2^c and cannot equal A since N does not
divide A. Subtracting A from this part therefore leaves a strictly
positive bounded integer. All other terms are positive. Expanding
in binary gives O(m_X m_Y₀) powers of two, with some bit at
bounded position. The same carrying argument gives

    k ≪ m_X m_Y₀,        L² ≫ k a V.                              (3)

## Combining the scales

If H≥a/k^(2/3), (1) suffices. Otherwise if V≤a/k^(1/3), (2)
suffices. In the remaining range V≥2k eventually and (3) suffices.
This contradicts the assumed vanishing ratio and proves a uniform
lower bound by subsequence extraction.

When Y₀=1 and H<a/4 the first congruence instead gives
N W_X+A≡0 modulo 2^(k−10). All terms are positive and A is odd,
so m_X≫k and L≫ak. For H≥a/4 use (1). This proves the second claim.

## The same penalty holds for the radical

In fact both conclusions hold with L replaced by log₂ rad(n).
Here rad(n) denotes the product of the distinct primes dividing n.
Use the prime-power separation in [FixedPaths §6](FixedPaths.md#6-consecutive-prime-rows)
at the scale J of each individual top, without assuming J comparable
to a. Among markers below J/2 there are at most a bounded number
of proper powers. To see the uniformity, if this count grew along
a subsequence, partition [0,J/2] into as many equal intervals as
the integer part of the square root of the count. One interval
contains unboundedly many proper powers of log heights between
J/2 and J and total intervening cost o(J). Extract a common
limiting height divided by J. All the indicated vertices have a
predecessor since their head is bounded. The proof in §6 with J
in place of a excludes more than four proper powers there. It
only uses the height scale and the step identities.

Write R=log₂ rad(n). Thus m_T≤O(1)+2R/J. The first k markers
of P now give R≫kH by distinctness of the prime rows.
If H≥a/4 this suffices. Otherwise the proof of (2) gives

    1+R/a ≫ a/(H+V),

and for V≥2k the proof of (3) gives

    (1+R/a)(1+R/V) ≫ k.

If H<a/k^(2/3) and V≤a/k^(1/3), the first display suffices.
If V>a/k^(1/3), the second implies (1+R/a)²≫k^(2/3).
For a single remaining top, m_X≫k again gives R≫ak.
This uses classical logarithmic forms in addition to the earlier
six-path reduction.
