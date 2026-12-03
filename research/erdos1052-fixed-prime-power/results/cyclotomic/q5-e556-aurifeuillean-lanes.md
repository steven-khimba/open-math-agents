# Aurifeuillean charge exclusions for repeated part 5^556

At every binary height, the charges
\[
  w\in\{1,4,7,10,13,16,19,22,25,28,87,146\}
\]
are impossible when the repeated part is \(5^{556}\).
Together with the [independent lower-charge core search](q5-e556-minimum-binary-charge.md),
the earlier global lower bound is \(w\ge18\). The subsequent [required-leaf core cuts](q5-e556-anchor-core.md) give \(w\ge26\). The [charge-26 calculation](q5-e556-w26-ownership.md) raises this to \(w\ge27\).
[Verifier](check_q5_e556_aurifeuillean_lanes.py) · [Output](q5-e556-aurifeuillean-lanes.out)

The full binary gain is \(R_w/(1+2^{-a})\), where
\(R_w=5^w/2^{\lfloor\log_2(5^w)\rfloor}\).
The mandatory core subtree has gain \(320/313\) and
uses one charge, so \(w\le555\). For odd \(a\), ordinary
3 divides the binary seed. For \(v_2(a)\ge2\), the binary
seed is \(2\bmod3\) and coprime to 5, so it has an
ordinary prime divisor congruent to \(2\bmod3\) that
supplies 3. In both cases the binary gain is at least
\(4/3\). Every listed charge has \(R_w<4/3\).

Suppose instead \(a=2m\) for odd \(m\). The
[height-one factor screen](q5-t1-prime-factors.md)
shows that \(m\) has a prime divisor \(\ell\ge1523\)
with \(\ell\equiv1,3\pmod8\). The inherited
\(4^\ell+1\) splits as
\[
  H_-H_+,\qquad H_\pm=2Y^2\pm2Y+1,
  \qquad Y=2^{(\ell-1)/2}.
\]
Exactly one factor contains 5, with valuation one.
After stripping this 5, the two resulting seeds have
disjoint ordinary descendant forests. The factor 5
itself is the only copy of 5 coming from the entire
binary seed, since \(5\nmid m\). Define the adjusted
charge of the divided packet to be its ordinary shift
charge plus one, and that of the untouched packet to
be its shift charge. The adjusted charges sum to at
most \(w\).

The untouched packet cannot be neutral. When its sign
is positive its neutral gain would be at least
\(2/(1+2^{-760})\), too large in the presence of the
fixed core subtree. When its sign is negative,
\(\ell\equiv1\pmod8\). Its neutral gain would be close
to one, so ordinary 3 would be absent from that
packet. The even-exponent neutral ladder is then
impossible. The divided packet has positive adjusted
charge by definition.
[Neutral ladder obstruction](q3-t1-aurifeuille.md)

For each sign put \(C_\pm=H_\pm/2^\ell\),
so \(|C_\pm-1|<2^{-760}\). For adjusted charge \(j\),
the packet gain is a dyadic multiple of \(R_j/C_\pm\).
For every \(1\le j\le555\), the exact replay verifies
that the sole multiple in \([1,2)\) is \(R_j/C_\pm\).
If the two positive adjusted charges are \(u,v\),
their gains have product below or equal to the full
binary gain. Consequently
\[
 u+v\le w,qquad
 R_uR_v\le R_w(1+2^{-760})^2.
\]
The replay tests the smallest possible product for
each sum bound and obtains exactly the listed
exclusions.

The charge \(w=15\) is excluded independently at every
binary height. Its full core gain is below \(4/3\),
so the core cannot contain ordinary 3 or any ordinary
label congruent to \(2\bmod3\). The existing exact
positive-core recurrence for \(w=15\) is therefore
applicable. Its input consists only of the core span,
the charge, and the positive-residue core seed
conditions.
[Positive-core replay at w=15](q5-s2-exact-core.md)
