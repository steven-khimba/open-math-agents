# A prime obstruction to reciprocal shadows of pure rays

For a pure prime ray \(p_{i+1}=2^{g_{i+1}}p_i-1\), put
\(s_i=\sum_{j\le i}g_j\) and
\(\lambda=\lim p_i2^{-s_i}>0\).
At every positive integer position \(t\), the quantity
\[
                           1+\lfloor2^t\lambda\rfloor
\]
is odd exactly at a mark \(s_i\), and at that mark equals
\(p_i\). Indeed the binary digits of \(p_0-\lambda\) are the
marks and there is no dyadic ambiguity, since an infinite
prime ray cannot have an eventually constant binary tail.
The nontrivial constant-tail case would be an eventual all-unit
ray, which repeats a prime divisor at an exponent equal to
its multiplicative order.

## Exact return at a prime already on the ray

Let \(q\) be any odd prime of the ray at a mark \(t\ge1\).
Let \(r>0\) be rational with reduced odd denominator \(M\),
and assume \(N=M2^t r\) is an even integer. Set
\[
                         T=\operatorname{ord}_{Mq}(2).
\]
Then
\[
                    \boxed{\quad
               |\lambda-r|\ge M^{-1}2^{-t-T}.
                            \quad}
 \tag{1}
\]
The bound does not require \(q\) to be coprime to \(M\).

To prove it, suppose that the error is strictly smaller.
If \(M>1\), at both positions \(t,t+T\) the scaled rational
is at distance at least \(1/M\) from any integer.
The rounded values \(1+\lfloor2^u\lambda\rfloor\) and
\(1+\lfloor2^u r\rfloor\) therefore agree there.
The correction \(M(1+\lfloor2^u r\rfloor)-M2^ur\) is the same
at both positions, since the scaled numerators are congruent
modulo \(M\). Their difference in rounded values is
\[
                     \frac{N(2^T-1)}{M},
\]
a positive multiple of \(q\). Thus the rounded value on
the actual ray at \(t+T\) is an odd larger multiple of \(q\),
which is impossible. If \(M=1\) and \(r\le\lambda\), the
same proof uses the constant correction 1. If \(M=1\) and
\(r>\lambda\), then even at \(t\) the actual rounded point
would be the even integer \(2^t r\), contrary to its being
the specified prime.

The test uses just two positions of the other ray. There is
no hypothesis on its intervening gaps and no finite-sieve
assumption: the forbidden modulus is an actual prime that
has previously occurred on that ray.

## Individual gaps in an arbitrary paired product

Suppose two disjoint pure prime rays have mantissas
\(\lambda_1\lambda_2=R\), where
\(R=A2^\kappa/B\) with \(A,B\) positive odd and coprime.
At any endpoint \(p\) of the first ray, with mark \(s\)
and next gap \(g\), the positive remainder bound gives
\[
        0<p2^{-s}-\lambda_1\le 2^{1-s-g}.
\]
Thus \(r=R2^s/p\) approximates \(\lambda_2\) from below
with error \(O_R(2^{-s-g})\), allowing the constant also
to depend on the fixed rays. For all sufficiently late
endpoints, its reduced odd denominator is \(M=Bp\), and
the even-numerator condition in (1) holds at any fixed
positive partner mark \(t\). Apply (1) there with its
actual prime \(q\). Since \(p\asymp2^s\), this gives
\[
                    g\le t+\operatorname{ord}_{Bpq}(2)+O(1).
 \tag{2}
\]
The \(O(1)\) is independent of \(p,g\) and of the choice of
partner mark and prime. The inequality can therefore be
minimized over partner marks. For any one fixed \(q,t\),
it gives \(g=O_{B,q}(\operatorname{ord}_p(2))\) for late \(p\),
since eventually \(p\nmid Bq\).
In particular, exceptionally small orders of 2 force a
correspondingly short individual outgoing gap. No synchronized
large gap on the opposite ray is needed.

An analogous bound applies to a single long repeated block
on the first ray, with no repetition assumption on its
partner. Suppose a fixed upward block has affine map
\(u\mapsto2^G u-C\), and put its fixed point
\(\alpha=N_*/D_*\), in lowest terms with \(D_*\) odd.
If that block is repeated through \(L\) bits after mark
\(s\), replace \(\lambda_1\) by
\[
              \lambda_1^*=(p-\alpha)2^{-s}.
\]
Its error is at most \(2^{-s-L}\), by the common binary word
through the ends of the repetitions. Equivalently, compose
the repeated affine map and bound the local remaining
mantissa correction and \(\alpha\) in \([0,1]\).

The reciprocal \(R/\lambda_1^*\) has reduced odd denominator
\(M\mid B\,\operatorname{oddpart}(pD_*-N_*)\).
For this fixed block one can choose a fixed partner mark
\(t\) late enough to clear its dyadic denominator and to
meet the even-numerator condition uniformly in \(p,s\):
indeed \(v_2(pD_*-N_*)\le s+O_{N_*,D_*}(1)\).
Equation (1) yields
\[
         L+v_2(pD_*-N_*)\le
                        t+\operatorname{ord}_{Mq}(2)+O(1).
 \tag{3}
\]
In particular a run of \(L\) unit gaps satisfies the same
bound with \(p-1\) in place of \(pD_*-N_*\).
It pays according to the odd part of \(p-1\), rather than
the size of \(p\), when that odd part has small order.

## An arbitrary spectator forest with a small collective order

Suppose a supplier forest of fixed rational total gain \(R\)
splits into one infinite pure prime ray and a disjoint
spectator forest. The spectator forest can have arbitrarily
many components, ordinary leaves, and attachments. Assume
its total gain \(S_\infty\) converges. The gain of the pure
ray is \((p_0+1)/\lambda\) by telescoping. At any finite
downward spectator cut \(F\), form the rational
\[
                    r_F=(p_0+1)\rho(F)/R .
\]
This tends to \(\lambda\) from below along an exhaustion.
If \(R=A2^\kappa/B\) as above, the reduced odd denominator
\(M_F\) divides \(A P_F\), where \(P_F\) is the product of
the spectator terminals. Indeed
\(\rho(F)=2^{B_F}q_{\rm core}^{W_F}/P_F\).
The even-numerator condition of (1) holds at any fixed
positive mark \(t\) of the selected ray once \(B_F\) grows.
The exact error inequality is
\[
 S_\infty-\rho(F)\ge
       \frac{R}{p_0+1}\,
       \frac{2^{-t-\operatorname{ord}_{M_F q}(2)}}{M_F}.
 \tag{4}
\]
Here \(q\) is the actual prime at that selected mark, not
the core prime.

If \(F\) retains every spectator label at most \(Y=2^x\)
and total core charge is bounded, the
[uniform reciprocal tail](limit-abundance.txt) gives
\(S_\infty-\rho(F)\ll(x+1)2^{-x}\) with a fixed constant.
Thus (4) gives the collective restriction
\[
     x\le t+\operatorname{ord}_{M_F q}(2)+\log_2 M_F
                                  +O(\log_2(x+1)).
 \tag{5}
\]
There is no bound on the number, width, or persistence
of spectator terminals. For example, if all their terminal
primes at such a cut divide one \(2^k-1\) or one \(2^k+1\),
their distinct product divides that binomial and (5) gives
\(x=O(k)\). For this last conclusion the order modulo
\(q A(2^k\pm1)\) is at most a fixed multiple of \(k\):
the order modulo the binomial divides \(k\) or \(2k\),
and lifting into a modulus multiplied by the fixed odd
integer \(qA\) increases it by at most \(qA\), the size
bound on the kernel of reduction.
