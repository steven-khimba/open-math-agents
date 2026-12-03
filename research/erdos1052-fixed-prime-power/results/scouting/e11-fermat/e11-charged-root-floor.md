# Lower bound for the charged Fermat root in the \(3^{11}\) branch

Let \(a=2^t\), \(t\ge94\), and let \(r\) be the unique charged prime
terminal of the binary packet. It divides \(2^{2^t}+1\), so
\(\operatorname{ord}_r(2)=2^{t+1}\). Since \(r\equiv1\pmod8\),
quadratic reciprocity for 2 gives \(2^{t+1}\mid(r-1)/2\). Hence
\(r=1+k2^{t+2}\) for a positive integer \(k\). Its positive charge
also gives \(r\equiv2\pmod3\).

For \(r\le2^{118}\) it suffices to check heights \(94\le t\le115\).
At each height enumerate every admissible multiplier and test
\(2^{2^t}\equiv-1\pmod r\) by exact modular exponentiation. The
enumeration includes composite labels, since the congruence is a
necessary condition for the prime terminal. The replay finds no
hits among 2,796,191 labels. Thus \(r>2^{118}\).
[Checker](check_e11_charged_root_floor.py) · [Replay](e11-charged-root-floor-118.out)

The retained normalized gain is
\(\rho=2/[(1+2^{-a})(1+1/r)]\). Its deficit satisfies
\[
  0<2-\rho<2^{1-a}+\frac{2}{2^{118}+1}<2^{-117}.
\]
For the last inequality, the difference between \(2^{-117}\) and
\(2/(2^{118}+1)\) exceeds \(2^{-236}\), which exceeds \(2^{1-a}\)
for the indicated heights. This sharpens the target window available
to the continuation search across the entire range.

## The other charge suppliers are below \(2^{92}\)

If an ordinary vertex \(p\) other than the deleted root supplies
positive charge, then \(p\equiv2\pmod3\). Its first possible ordinary
parent is at least \(4p-1\), because the only smaller even multiplier
is 2 and \(2p-1\) is divisible by 3. Subsequent labels grow at least as
\(x\mapsto2x-1\). Hence the gain of the upward path beginning at
\(p\), including \(p\), is at most
\[
 (1+1/p)\,\frac{4p}{4p-2}=1+\frac{3}{2p-1}.
\]
For \(p\ge2^{92}\), deleting that path preserves the small mandatory
labels 5 and 11. It reduces the spare charge from five to at most
four. The deficit in normalized gain after the deletion is less
than \(2^{-117}+6/(2p-1)<2^{-90}\). This is the excluded interval
for the [charge-four replay](../../cyclotomic/q3-charge-bounds.md#reusing-the-odd-case-gap-in-the-pure-fermat-branch).
Thus \(p<2^{92}\), as required by the finite continuations.
