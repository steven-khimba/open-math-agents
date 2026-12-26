# Power bounds for the defect of a unitary perfect number

Let n be unitary perfect, a=v₂(n)≥1, Y=2^a+1 and X_q=q^v_q(n).
Write log for log₂ and put θ=𝔄/ln 2, where 𝔄 is Artin's constant.
The following are written deductions using the external theorems below.

* In any [whole-power forest](DefectCarry.md) with V odd vertices
  reached from 2, put Δ=a+1−V. Then

      Δ ≥ a^(θ/(2+θ) − o(1)).                                  (1)

* At each odd prime q dividing n choose one nontrivial incoming
  q-part M_q of a single X_p+1, allowing p=2. Put J_q=X_q/M_q,
  G=∏ J_q over all odd q, and R=a+1−ω(n/2^a). Then

      R + 2 log G ≥ a^(θ/(3+θ) − o(1)).                        (2)

The exponents are approximately 0.21244 and 0.15242. In each case
every fixed smaller exponent works for all sufficiently large a,
uniformly in the choices. In particular (2) permits choosing a largest
payment everywhere, with no restriction on the odd part of a. A bounded
R would require G to grow faster than every polynomial in a. Neither
estimate rules out a large defect or large remaining payments.

## Inputs and provenance

The [earlier run argument](../erdos1052-research/research/erdos1052/erdos1052-mediated-run-tariff.md)
used primitive-root primes dividing a particular payment. Here we
use every small primitive-root prime, remove long runs simultaneously
throughout a branching forest, and integrate the resulting inequality
over the length threshold. For (2) two applications of abc control
where a path leaves a vertex with several suppliers.

We use the density of primes p for which 2 has order p−1, relative to
all primes, equal to 𝔄. The precise input is
[Prizmic, part ii](https://github.com/markprizmic1-source/artin-lean/blob/2d3fe54851211576235cba6c82e85b45a2ba8dda/Solution.lean#L34-L39)
at a=a₀=2, b=1. The [Palomar entry](https://data.palomar-registry.org/entries/PALOMAR-2026-12-15-000073-v1.json)
records verification of the composition of Niedzielski's formalisation
of Hooley's result with OpenAI's extended Riemann hypothesis theorem.
The downloaded challenge and solution SHA-256 digests matched its
verification fields. The challenge has deliberate placeholders.
For (2) we also use the [rational abc bound](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/ABC/Effective/Main.lean#L56-L59)
for every fixed increment ε>0. These are external inputs. We have
not rebuilt those proofs locally. The dependencies are explicit so
the implications can also be read with these inputs as hypotheses.

## Forest and cost

The product identity ∏(X_p+1)=2n gives ∏ incoming q-parts = X_q
and ∑ over odd q of v₂(X_q+1)=a+1. In (2) follow the selected arrows
from 2. A reached odd vertex has a unique parent, so there is no
reachable cycle. In (1) follow the given whole arrows and set J_v=1,
M_v=X_v at every reached vertex. In both cases write

    Y = E₀ ∏_{roots r} M_r,      X_v+1 = 2 E_v ∏_{children w} M_w,
    H = log(E₀ ∏ E_v),           Z = H + ∑ log J_v,

with positive integer E and the last two products and sum over
reached odd vertices. Cancellation gives

    2^(V+H) = Y ∏ J_v ∏(1+1/X_v).

In particular a−V≤H. In (1), the right side is at most 2^(a+1)
by unitary perfection, hence Z≤Δ. In (2), the factors of 2 in E
cost at most R and the odd factors are unselected payments counted
once each. Thus H≤R+log G and Z≤R+2 log G.

It suffices to treat Z≤a. Every reached X_v is at most Y∏ J_w
since M_child≤X_parent and M_root≤Y. Hence its exponent is at
most 2a+1. A vertex is regular if E=J=1 and it has one child.
There are at most Z vertices with EJ>1. Every leaf is among them,
as X_v≥3. Branching vertices number at most the leaves by counting
edges. Thus at most 2Z vertices are irregular. The maximal nonempty
runs of regular vertices have lengths h_i with

    ∑ h_i ≥ a−3Z,      #runs ≤ 2Z,       h_i ≤ a+1.

Indeed each ends immediately above a different irregular vertex.

## A modulus forced by a long run

Set L=⌈5 log(4a)⌉ and T₀=(log a)². For real T≥T₀ let Q_T be
the product of all odd primes p≤T−L at which 2 is primitive.
The density input, the prime number theorem and partial summation
give log Q_T ≥ cT for every fixed 0<c<θ and sufficiently large a,
uniformly for T≥T₀. Indeed the natural-log weighted sum up to x is
(𝔄+o(1))x, and L/T tends to zero uniformly.

For a run of length h≥T let M be the payment into its immediate
bottom neighbour. The regular vertices from bottom to top are

    1+2^j(M−1),       1≤j≤h.

If M is not 1 modulo p for some p|Q_h, the primitive root property
gives a j among L+1,…,L+p−1 with p dividing that vertex. It must
equal p^e. But the odd and even cases of lifting the exponent give

    j ≤ v₂(p^e−1) ≤ v₂(p−1)+v₂(p+1)+v₂(e) < L

using p≤a+1 and e≤2a+1 for large a. This is impossible. Thus M and
the top payment are both 1 modulo Q_h, hence also modulo Q_T.
In particular log M≥ch because M>1.

## Counting pieces at a fixed threshold

Remove all N runs of length ≥T. Each has a piece immediately below
it extending down to, but excluding, the next removed runs on each
path. These N nonempty pieces are disjoint. Ignore any leftover
vertices above them. In the forest on the N runs, each has as
children those next runs. Call its piece a leaf, unary or branching
according to that child count. Write

    b_C = ∑_{v in piece C} (1+log E_v+log J_v),
    ∑ b_C ≤ 3Z + ∑_{h_i<T} h_i.                                (3)

The basic size estimate is log M_v ≤ 1+log E_v+∑ log M_w over its
children. Iterating bounds a closed subtree's log payment by the sum
of 1+log E in it. For a path in a unary piece leading to the next
run, write C_v=2 E_v ∏ M_w over children off that path, so that
X_v=C_v M_next−1. All side subtrees are closed and disjoint.
The sum of log C_v over any segment of this path is therefore at
most the piece cost even after reserving all its log J charges.

Every leaf piece costs ≥cT by the size of its root payment. In a
unary piece with J=1 all along this path, substitute 1 for the top
payment of the next run. The resulting integer at the piece root
is 1 modulo Q_T. It is strictly above 1 because all C_v≥2 and at
least one C_v>2. Otherwise the piece root would be regular, contrary
to maximality of the preceding run. Its log is at most b_C. Thus it
also costs ≥cT. Call these two types good and let K count them.

In (1) all unary pieces qualify. Branching pieces number at most the
leaves, so N≤2K. This gives ∑ b_C ≥ cTN/2. Proceed directly to the
last section for (1).

## Split unary pieces

For (2) call the remaining unary pieces split, meaning some J>1
on their path. Fix 0<d<c<θ with c<3/4. Choose 0<ε<c−d.
All constants below may depend on ε. In any application of abc to
positive x+y=z, set g=gcd(x,y). If the product of the radicals of
y/g and z/g is at most W, then

    log z ≤ (1+ε)(log x + log W) + O_ε(1).                     (4)

Indeed the radical of x/g is at most x/g. On undoing division
the remaining term is −ε log g≤0. No coprimality of the original
affine coefficients is required.

Take a split piece C, the next run of length h≥T and its piece D.
Let U be the lowest vertex with J_U>1 on the path in C.

**When D is split**, let W be the highest path vertex there with
J_W>1. All intermediate path vertices have J=1. Compose the maps
from U inclusive to W exclusive, going upwards, to obtain

    X_U = A M_W − B,     1≤B<A,     log A=h+u.

Each step multiplies A by C_v and sends B to C_v B+1, starting at
(1,0). The run contributes 2^h to A. Thus log of the odd part of A
is at most u, and u+log J_U+log J_W≤b_C+b_D by the side subtree
estimate. If v is the log of the product of path multipliers in D
above W, then v≤b_D. The payment just below the run is at most
2^v M_W, so log M_W≥ch−v.

Apply (4) with x=B, y=X_U and z=A M_W. The prime bases of X_U and
M_W divide J_U and J_W respectively. Consequently

    h+u+log M_W ≤ (1+ε)(h+2u+1+log J_U+log J_W)+O_ε(1).

Since (c−d−ε)h grows uniformly, for all sufficiently large a,

    dT ≤ (1+2ε)b_C + (2+2ε)b_D.                                (5)

**When D is a leaf**, let y denote its root payment. Compose only
the part from U down to the top of the intervening run. Now

    X_U = A 2^h(y−1) + (A−B),   1≤B<A,    u=log A,

where u+log J_U≤b_C. Apply (4) taking x=A−B and z=X_U. With
m=log(y−1)≤b_D we get

    h+u+m ≤ (1+ε)(1+2u+m+log J_U)+O_ε(1).

For sufficiently large a this gives

    dT ≤ (1+2ε)b_C + ε b_D.                                    (6)

Let P count edges of types (5) and (6). Write L₀, U₀, B₀, S for
the counts of leaves, good unary, branching and split pieces. Each
child has at most one parent, so S≤P+U₀+B₀. Since B₀≤L₀ and
K=L₀+U₀, we have N≤3K+P. A split piece occurs at most once as
a parent and once as a child. Leaf costs used in (6) occur only
once. Summing and adding 3dTK gives

    dTN ≤ (3+4ε) ∑ b_C.                                       (7)

## Integrating over the threshold

Put F(T)=3Z+∑ min(h_i,T). For almost every T in [T₀,a+1],
F'(T)=N. By (3) and the bounds above,

    (1+λ) T F'(T) ≤ F(T),

where λ=c/2 in (1) and λ=d/(3+4ε) in (2). The piecewise linear
function F is positive. Integrating its logarithmic derivative gives

    a ≤ F(a+1) ≤ (3+2T₀) Z ((a+1)/T₀)^(1/(1+λ)).

For fixed λ this yields Z≥a^(λ/(1+λ)−o(1)). Taking c and d
arbitrarily close to θ and ε arbitrarily small proves both bounds.

[Lean](ArtinForest.lean) checks local affine, congruence, cost and
counting implications. [Axiom report](ArtinForest.log). The forest
decomposition, prime-density application, abc reductions and integration
are written proofs. There is no effective numerical threshold claimed.

[Finite controls](check_artin_forest.py) check rational enclosures for
the displayed exponents, the primitive-root orbit calculation, marked
forests through eight vertices and affine identities including common
factors. [Results](artin_forest_checks.log). The enclosures justify
the convenient strict exponents 0.21244 and 0.15242.

For the prime-power exception, squaring first avoids parity cases.
If 2^j divides p^e−1, then it divides p^(2e)−1, so LTE gives
2^j ≤ (p+1)(p−1)(2e). This is below 2^L for the p and e above.
The Lean lemma run_exception checks this implication through the
multiplicative bound.
