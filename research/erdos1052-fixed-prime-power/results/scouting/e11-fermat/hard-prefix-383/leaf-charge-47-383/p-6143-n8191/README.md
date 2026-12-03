# Charged leaf 6143 with first additional neutral 8191

There are two charges beyond the first seven ordinary leaves. One is
on leaf 6143 and the other is on the charged nonleaf \(q\). In this
pair the charged leaf precedes 8191, so they are the eighth and ninth
leaves. The normalized gain is required to lie in \((2-2^{-114},2)\).
Write M17, M19 and M31 for 131071, 524287 and 2147483647.

The initial \(q<2^{92}\) and the original gain gap are inherited
from the parent pure Fermat branch. The bit-74 path-reinsertion band
closes in three disjoint neutral leaf scopes. M17 is either absent,
or it is present and M19 is absent or present. The three runs use
403,767, 406,657 and 1,818,033 nodes, proving \(q<2^{76}\) throughout.
A present neutral is prescribed in chronological leaf order. An
absent neutral is added to the forbidden labels. All leaves remain
when the upward path from \(q\) is removed, so each scope is inherited
by the projection.

The further bands lower the deadline to \(q<2^{34}\) without M17 and
\(q<2^{36}\) with M17 and without M19. With both M17 and M19 present,
splitting by M31 reaches \(q<2^{46}\) in both cases. Both bit-38
proofs use a 771-call depth-14 census and a disjoint modulo-eight
partition. Without M31, residue 1 is replaced by modulo-sixteen
residues 1 and 9, which both close. With M31, an ordinal-capped replay
of residue 1 leaves only ordinals 1 and 657. A depth-17 census under
each one gives 5 and 49 subcalls. The four modulo-four parts of each
scope all close. Thus \(q<2^{40}\) whether M31 is present or absent.

## Completed absence and ancestry panels

With both M17 and M19 absent, the comparable shape closes. In the
incomparable shape the original gap excludes arity three or more and
arity two. Unary reinsertion gives \(q<2^{30}\). The smaller menu has
eight least-atom classes, all terminal in the original-gap replay.
This closes the complete absence panel, including arbitrary later
neutral leaves.

With M19 but without M17, the comparable shape and incomparable
arities at least two are excluded. The residual is incomparable
unary \(q<2^{32}\). With M17 and without M19, incomparable arities
at least two are also excluded. The comparable shape there has the
stronger deadline \(q<2^{32}\) and eight least-atom classes. Seven
close with the usual carrier frontier condition. The last class,
least atom 6143, contains exactly eleven unary chains and one binary
fork with immediate children 6143 and 8191 and root 1207615511.

The eleven chains and the fork are screened by prepaying the exact
rational gain of the forced subtree, forbidding its labels as future
vertices, and starting its root as an additional open slot. The
ordinary leaves removed from the chronological prescription are
above the first seven. Only the subtree root can have a parent
outside the subtree by unique supply. The prepaid charge is two
and the charged nonleaf already supplies the required early event.
Any witness in the original scope therefore gives an allowed
continuation of the prepaid search. The twelve runs all close.

`python3 audit.py` checks the source hashes, regenerates the carrier
menus, verifies interval and partition coverage, and reports what
remains. Its optional `--checker-dir` reruns the cited successful
binary searches. This is a partial certificate for the leaf pair.

In the presence of M17, M19 and M31, the incomparable binary
subtree closes when its smallest leaf is 47, 127, 383 or 8191.
The [prepaid replay](D1-binary/README.md) covers 368 subtrees.
