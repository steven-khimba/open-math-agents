# Conditional support exclusion for a later simple-5 denominator

This note certifies a narrow arithmetic consequence of a denominator printed
by an incomplete `a=55`, simple-5 search continuation.  It does not recreate
the continuation's full recursive state, prove that the displayed nineteen
rows are its complete prefix, or exclude the simple-5 phase.

Take the reported reduced denominator

\[
\begin{aligned}
D={}&914911951970068001615751004797743600599674891601924464723619687843911265\\
&547844976292733680894901251678404460951853533292067549731973988931372363\\
&192526696881992379174830844964833384931544301975929157514994505752156892\\
&5420560507256652807494010972749448123061297.
\end{aligned}
\]

Assume the reported remaining dyadic budget is `18`, and use the first
nineteen prime-power rows recorded in the earlier simple-5 checkpoint.  The
replay confirms that their bases are coprime to `D`.  It partitions `D` by
successively taking complete gcd support with every prime below `65537` and
with the successor of each of those nineteen rows.  The result consists of
twenty pairwise-coprime nontrivial blocks whose product is exactly `D`.

Each block contains a prime divisor, and pairwise coprimality makes these
twenty divisors distinct.  Conditional on `D` being the reduced denominator
at a valid search state, none can be an accepted base, so at least twenty new
physical bases are necessary.  Since each odd row costs at least one dyadic
unit, this is incompatible with the stated budget:

\[
20>18.
\]

The conclusion is therefore only: **a valid state having this exact reduced
denominator, these already accepted bases, and remaining budget 18 is
impossible**.  It does not certify the logged search path, its termination,
or any whole phase exclusion.

[`erdos1052-a55-simple5-later-support-replay.py`](erdos1052-a55-simple5-later-support-replay.py)
performs the exact gcd, recomposition, coprimality, primality, and budget
checks.
