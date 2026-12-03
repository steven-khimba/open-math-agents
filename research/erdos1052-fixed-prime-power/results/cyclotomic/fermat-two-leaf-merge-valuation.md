# Exact terminal valuation for two neutral class-3 arms

Consider a pure Fermat packet at \(a=2^t\) with \(t\ge4\).
Take a neutral component with exactly two leaves
\(2^{k_1}-1,2^{k_2}-1\), where both exponents are
\(3\bmod4\) and at least \(t+1\).
Assume no vertex in the component is at most 5,
and ordinary 5 is not supplied in the component.
As in the near-minimal root cutoff analysis, neutrality
here includes having all its primes \(1\bmod3\).

The component has a unique fork, two unary arms from
the leaves to its children, and a unary path from the
fork to the root. Put \(h\) equal to the number of
steps strictly above the fork. Then at least one of
the following holds.

- There are at least \(t+1\) consecutive terminal unit
  steps strictly above the fork.
- The two arms have length zero, the fork shift has
  valuation 1, and \(h\le1\).
- Exactly one arm has positive length. The steps above
  the fork are all units, the fork shift has valuation
  1, and the final shift of the nonempty arm has
  valuation at least \(t+1-h\).
- Both arms have positive length, \(h\le1\), the fork
  shift has valuation 1, and the final shift on **each**
  arm has valuation at least \(t-1-h\). If either is
  less than \(t+1-h\), the two final shift valuations
  must be equal.

In particular, apart from the two direct leaves with at
most one top unit step, the component's internal dyadic
span is at least \(t+2\). In the last case the stronger
lower bound is \(2t-2\).

## The unary arms and the modulus 5

The Mersenne leaves are \(2\bmod5\).
An ordinary unary shift \(p\mapsto2^g p-1\) here
has odd \(g\). A first step on either arm must have
\(g\equiv1\bmod4\), sending residue 2 to 3; the other
odd class gives a multiple of 5. All later steps on
that arm have \(g\equiv3\bmod4\), staying at residue 3.
Thus a child of the fork is \(2\bmod5\) for an empty
arm and \(3\bmod5\) for a nonempty arm.

If the first alternative fails, all \(h\) top steps
are units and \(h\le t\).
Indeed a nonunit unary shift would reset the valuation
of the label minus one to 1, and the Fermat root needs
valuation at least \(t+2\). Therefore the fork label is
\(1\bmod 2^{t+2-h}\), and its shift has valuation 1.
When the two arms are both empty or both nonempty,
the fork label is \(2\bmod5\). Two consecutive units
above it would reach zero modulo 5, so \(h\le1\).

## Reading the terminal condition through the fork

For the \(i\)-th arm, with internal span \(s_i\),
write its terminal label as \(2^{k_i+s_i}-\delta_i\).
The deficit starts at 1 and follows
\(\delta\mapsto2^g\delta+1\) at each arm step.
With \(H=t+1-h\), the fork congruence becomes
\[
  \delta_1\delta_2\equiv1\pmod{2^H}
\]
because the leaf exponents are at least \(H\).
For an empty arm \(\delta_i=1\). Otherwise
\(\delta_i=1+2^{g_i}d_i\), with \(g_i\) the last gap
and \(d_i\) the previous odd deficit.
Every arm prefix deficit is either 1 or 3 modulo 8.
A gap of 1 can occur only at the first step, producing
3, and every other possible gap is at least 3.

If only one arm is nonempty, the valuation is \(g_i\).
If both last gaps are different, then
\(v_2(\delta_1\delta_2-1)=\min(g_1,g_2)\).
If they are equal to \(g\ge3\), that valuation is
\[
  g+v_2(d_1+d_2+2^g d_1d_2)\le g+2.
\]
Indeed \(d_1+d_2\bmod8\) is one of 2, 4, and 6.
If the common gap is 1, both arms have length one and
their deficit product is 9, so the valuation is again
at most \(g+2\). This proves the alternatives and
the internal-span bounds.

In the direct-leaf exception the root has the exact form
\[
  r=1+2^{h+1}\bigl((2^{k_1}-1)(2^{k_2}-1)-1\bigr),
  \qquad h=0,1,
\]
hence \(v_2(r-1)=h+1+\min(k_1,k_2)\).
This is a residue class 0 or 1 modulo 4.
Across different such components these valuations are
distinct, since the leaf exponents are distinct and all
are \(3\bmod4\).

For any nonempty collection of direct-leaf exceptions,
the valuation of the root product minus one equals the
smallest individual valuation in that collection.
The smallest linear term is unique, and all cross
terms have strictly higher valuation. The complementary
root product has exactly that same valuation, since
the whole seed product is \(1\bmod2^E\) and the
smallest valuation here is less than \(E\).
Thus the direct-leaf exceptions cannot be the whole
packet and impose an exact valuation on whatever
components remain.

At the [near-minimal root cutoff](fermat-irregular-mass-limit.md)
all but \(o(\sqrt{E/\log E})\) fork components have exactly
two class-3 leaves. The same exceptional-count bound
covers leaves of exponent below \(t+1\). Thus either
the fork components spend internal span on the scale
\(t\sqrt{E/\log E}\), or all but a vanishing fraction
of them are in the direct-leaf exception. More precisely,
if their total internal span is \(o(t\sqrt{E/\log E})\),
all but \(o(\sqrt{E/\log E})\) are of this direct form.
Their distinct valuations then give the complementary
product constraint above.

The [equal-gap carry estimate](FermatTwoLeafCarry.lean)
is checked in Lean.
