# Exact parity and seed losses in the prefix recurrence

Use binary logarithms. Let \(n\) be unitary perfect and order all
full prime powers \(X_1<\cdots<X_m\), including the binary block
\(2^a\). Put

    B_i=2\prod_{j<i}X_j,       N_i=\prod_{j<i}(X_j+1),
    D_i=B_i-N_i,               S_i=\log(mB_i).

For every proper prefix \(D_i>0\), and the usual product argument gives

    H_i=\log X_i \le S_i-\log D_i,
    S_{i+1}\le 2S_i-\log D_i.                                  (1)

The elementary estimate drops the last term. Parity and the binary
seed primes identify a part of it exactly.

Let \(j_0\) be the index of \(2^a\), and set

    c_i=\sum_{j<i,\ j\ne j_0}\nu_2(X_j+1).

The valuation identity gives

    \sum_{j\ne j_0}\nu_2(X_j+1)=a+1.                            (2)

Before the binary row, \(\nu_2(B_i)=1\). After it,
\(\nu_2(B_i)=a+1\), whereas \(\nu_2(N_i)=c_i\). Hence for every
proper prefix after the binary row, (2) gives \(c_i<a+1\) and

    \nu_2(D_i)=c_i.                                               (3)

Now write \(Y=2^a+1\). For each seed \(p\mid Y\), put
\(y_p=\nu_p(Y)\), and let

    Y_i=\prod_{\substack{p\mid Y\\X_p\text{ occurs before }i}}p^{y_p}.

Once the binary block and \(X_p\) both occur in the prefix,
\(p^{y_p}\) divides both \(B_i\) and \(N_i\). Indeed the full block
at \(p\) contains at least the \(y_p\) copies supplied by the binary
block. Consequently, after the binary row,

    2^{c_i}Y_i\mid D_i,
    H_i\le S_i-c_i-\log Y_i,                                    (4)
    S_{i+1}\le2S_i-c_i-\log Y_i.

This is an unconditional strict loss, independent of abc. Iteration
gives the explicit weighted form

    S_{m+1}\le2^mS_1-
      \sum_{\substack{i>j_0\\i\le m}}2^{m-i}(c_i+\log Y_i).       (5)

The same proof works for a fixed integral unitary abundancy after
including the fixed numerator in \(B_i\), with the corresponding
fixed-prime corrections.

## Why this does not by itself change the exponential base

Neither parity nor the original seed set forces the sum in (5) to
have positive density on the early, highly weighted indices. The
binary block may occur near the end of the ordering, and the seed
blocks may occur with it. For example, the constraints permit the
binary height and the total seed height to be concentrated in the
last two rows. Then (4) gives a genuine final loss, but only changes
the elementary \(2^m\) bound by a constant factor.

Thus a bound \(S_{m+1}\ll\lambda^m\) with fixed \(\lambda<2\) needs
an additional mechanism producing fresh common divisors at a
positive density of scales. Repeated upward recipients, successor
radicals or the chain-sieve restrictions are possible sources.
Parity and the initial binary seeds supply an exact bookkeeping term,
but no such density statement on their own.
