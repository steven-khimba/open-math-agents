# Powers of three in width-one forest disagreement

Two disjoint eventually neutral pure prime rays cannot have
normalized mantissa slope \(3^j\) for \(1\le j\le14\).
Here normalization removes an arbitrary dyadic power and the
orientation may be reversed. Slope one is already impossible
because aligning the binary positions would make the prime
labels coincide.

This excludes the following way for two distinct fixed-core
\(3^{11}\), \(3^{13}\), or \(3^{19}\) limiting forests to have
the same gain. Suppose each side has at most one divergent
root at every sufficiently late numerical cut. Suppose also
that the sets of shared labels consumed by divergent vertices
are finite and identical on the two sides. Then the ordinary
supports coincide.

## From the actual discrepancy to two mantissas

Let \(D_1,D_2\) be the divergent supports. The total log gains
converge, so cancellation of shared gain factors gives
\(\rho(D_1)=\rho(D_2)\). A finite nonempty disagreement on both
sides cannot have equal gain, by the
[exact discrepancy ratio](finite-limit-disagreement-frontier.md)
at the last differing cut. If one side is empty, the other
would give gain greater than one.

For an infinite divergent side, eventual width one forces
each new divergent label to consume the preceding divergent
root. Every positive charge and every common child attachment
on that side happens within a finite initial segment. Thus the
divergent path is eventually pure and neutral. If the opposite
divergent set were finite, the infinite side would have an
irrational gain by the
[one-ray obstruction](limiting-forest-defect-spikes.md#one-growing-path-cannot-have-rational-gain-even-with-infinitely-many-charges),
times the rational gain of its finite initial part. This
contradicts equality.

It remains to consider two infinite divergent sides. For a late
finite prefix on side \(i\), let \(p_i\) be its unique divergent
root, \(S_i\) its full binary span, \(J_i\) its fixed total
charge, and \(C_i\) the product of the common children consumed
by that side. The ordinary child factors cancel within each
divergent portion, giving
\[
  \rho(D_{i,\mathrm{prefix}})
       =\frac{2^{S_i}3^{J_i}C_i}{p_i}.
\]
This holds even if the early divergent vertices branched. The
limits \(\lambda_i=\lim p_i/2^{S_i}\) exist and are positive:
the eventual pure shifts give the usual telescoping mantissas
after multiplying by a fixed dyadic factor. Their ratio
therefore satisfies
\[
   \frac{\lambda_1}{\lambda_2}
      =3^{J_1-J_2}\frac{C_1}{C_2}.
\]
The assumed common child sets give \(C_1=C_2\). The three fixed
cores have binary charge at most 14 after the common fixed core
has been removed, so \(|J_1-J_2|\le14\). The divergent rays
are disjoint and the slope is excluded.

This conclusion concerns a finite common-attachment set. It
allows the shared ordinary forest itself to be infinite.

## Exact carry replay

The [replay](check_three_power_ray_slopes.cpp) is a compact
implementation of the
[neutral ratio automaton](commensurate-prime-rays.md).
For integer slope \(a\), write \(2^t z=n+y\) with \(n\)
integral and \(0\le y<1\), and set \(c=\lfloor a y\rfloor\).
The prefix integers in the two coordinates are \(n\) and
\(an+c\). Store the state \(I=an+c\) after reducing \(n\)
modulo the sieve modulus \(m\). Its two possible successor
states are \(2I\) and \(2I+1\) modulo \(ma\). An even prefix
marks the corresponding odd prime. Both even prefixes
are tested modulo 3 and then modulo 5 and 7.

At the first stage the modulus is 6. Compute the strongly
connected components with branching internal edges. An infinite
nonperiodic trajectory has to remain eventually in one of these
components. Lift only their states to modulus 30, and only the
remaining branching states to modulus 210. Projection of an
infinite trajectory cannot move infinitely among distinct
components of any of the finite graphs. Branching-free components
give eventually periodic binary digits and rational mantissas,
excluded for pure prime rays.

The [replay output](three-power-ray-slopes.out) excludes all
fourteen powers. Modulo 5 suffices except at \(j=12\),
where the 41 surviving branching states all close modulo 7.
From the repository root run

~~~sh
c++ -O3 -std=c++17 -Wall -Wextra -Wpedantic \
  results/cyclotomic/check_three_power_ray_slopes.cpp -o /tmp/three-power-ray-slopes
/tmp/three-power-ray-slopes 14
~~~

## One unmatched shared root

The same cancellation also treats some unequal common child sets.
Suppose their symmetric difference consists of one label \(p\).
Then \(C_1/C_2\) is \(p\) or \(1/p\), so the normalized slope is
one of \(p3^j\) or \(p/3^j\), up to inversion, where \(j\) is the
absolute charge difference. The
[one-root replay](check_single_shared_root_slopes.py) closes all
of these slopes for the following labels and budgets.

| Unmatched shared label | Maximum difference in charge |
|:---|---:|
| \(5,11,17,19\) | 8 |
| \(47,53\) | 7 |

Consequently the width-one uniqueness conclusion also applies
with a single unmatched shared root of one of these sizes and
the indicated charge cap. For example, two stabilized \(3^{11}\)
Fermat forests cannot satisfy these width bounds while disagreeing
only in whether one of 11 or 19 is used as a shared child of
their divergent pieces. On the side where such a child is
unused it is a permanent root. A common supplier on that side
would also occur on the other side and violate supplier uniqueness.

The replay uses the general rational-slope graph and obtains
[98 exclusions](single-shared-root-slopes.out), all with
prime screens at most 11.

~~~sh
python3 results/cyclotomic/check_single_shared_root_slopes.py
~~~
