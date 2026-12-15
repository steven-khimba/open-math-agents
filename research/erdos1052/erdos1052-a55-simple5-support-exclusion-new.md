# The first exponent-55 simple-5 frontier is excluded

The partial checkpoint in
[`erdos1052-a55-simple5-partial-checkpoint-new.md`](erdos1052-a55-simple5-partial-checkpoint-new.md)
initially certified only sixteen compulsory future bases against a remaining
dyadic budget of eighteen.  Arithmetic already present in the prefix splits
its 213-digit cofactor into five pairwise-coprime nontrivial blocks.  This
raises the certified support beyond the budget and excludes this exact search
frontier without factoring any of those blocks.

This is a branch exclusion, not yet an exclusion of the whole simple-5 phase.
The originating depth-first search stopped at this first hard denominator, so
other branches must still be resumed and exhausted.

## A factorisation-free support split

The old cofactor has the exact decomposition

\[
 C_{213}=G_1G_2G_3G_4G_5,
\]

where

\[
\begin{aligned}
G_1={}&41275621,\\
G_2={}&43566774524335144948371487,\\
G_3={}&1201634438778747090293034628017548060433831394076002126871,\\
G_4={}&185607343437756633228241033880747982025326686060874421402719732588998367\\
&8061779868413523974572135500045730277524217,\\
G_5={}&48912491.
\end{aligned}
\]

Exact recomposition and every pairwise gcd are checked by the companion
replay.  Each nontrivial block has a prime divisor, and pairwise coprimality
makes those five prime divisors distinct.  The blocks are also coprime to the
fourteen previously known denominator bases and to every prefix base.  No
primality test or complete factorisation of a block is used.

Hence the reduced denominator forces at least

\[
14+5=19
\]

distinct future physical bases.  Every odd physical row consumes at least one
dyadic unit, whereas only eighteen units remain.  Thus this frontier is
impossible.

The first four blocks arise successively as gcds of the remaining cofactor
with the successors of the last four prefix rows; the fifth is the residual.
Thus the certificate uses only arithmetic already present at the checkpoint.

[`erdos1052-a55-simple5-support-exclusion.py`](erdos1052-a55-simple5-support-exclusion.py)
replays the complete certificate.
