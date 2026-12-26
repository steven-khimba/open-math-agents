# Three paths with arbitrary odd anchors at small Fermat factors

**Computer-assisted bound.** Take three paths starting at positive
odd integers, with steps X′ = 2^u X − 1 for positive integers u.
Every vertex **after** its anchor must be an odd prime power greater
than one. The bases of these powers are distinct across and within
all three paths. The anchors may be composite, repeated or one.
Write P₁,P₂,P₃ for the endpoints. Assume

    D P₁ P₂ P₃ = 2^(bm)+1,     D=2^b+1,     b in {4,8,16,32,64},

where m>1 has least prime divisor greater than 43. Then some path
has total cost at most 249. No additional binary supply condition
or unitary perfect identity is needed.

In particular a growing head Y=2^t C−1 can be represented by
prepending the odd anchor C. Its total cost includes t, even when
Y is the only actual vertex on the path. This observation applies
when C varies as well. If the other two paths have bounded heads
and growing endpoints, the estimate excludes t tending to infinity.

## Real vertices in the tested window

Adapt [ThreeSmallPower](ThreeSmallPower.md). Suppose all costs S
are at least 250. At a first step of cost u the excess X′−1 is
at least 2^(u−1), including for anchor one since then u≥2. Each
later step of cost v increases this excess by a factor at least
2^v. Thus P>2^(S−1) and bm>206.

Write P=2^S C−V. The one-bits of V are the reverse cumulative
costs, including zero and excluding the anchor. Call them markers.
At a marker j≤205 with lower bits v=V mod 2^j the vertex is

    X=(P+v)/2^j > 2^44.

At least 45 units of cost remain. Every further reverse marker
within 42 cost units therefore represents an actual prime power.
At all precisions N≤206 we have

    D V₁ V₂ V₃ ≡ −1 modulo 2^N.

As in ThreeSmallPower, the quotient (2^(bm)+1)/D avoids every
odd prime through 43 by the order and lifting calculation. The
top bases have order for 2 with 2-part 2b. They are 1 modulo 8,
so quadratic reciprocity for 2 gives Pᵢ≡1 modulo 4b. Thus each
word begins with log₂(4b) low ones. A top 2 modulo 3 has an
actual predecessor divisible by 3 since the first reverse step
costs one. There cannot be two such tops and their product is
1 modulo 3. Thus all three start at residue 1 modulo 3.

For a marked power r^e with odd r≤43, the first reverse cost
ν₂(r^e+1) is at most five. Thus the predecessor is an actual
prime power even if the marked vertex is the first actual row
one might have expected above a virtual anchor. The odd-quotient
argument of ThreeSmallPower applies unchanged. An even exponent
would have to be 2^k. For k≥41 the first 42 reverse unit steps
repeat the base r at the order of 2 modulo r. For 3≤k≤40 use
the same 494 proper-divisor tests within k+1 steps, and k≤2
fails by size. The only possible tested bases are therefore
3,7,31 with odd exponent and reverse costs 2,3,5 respectively.
At 3 the same odd-quotient argument applied to a proper odd
divisor of e proves e prime. Since 3^e>2^44 this gives e>21,
coprime to p−1 for each auxiliary prime p≤43.

## Allowing a terminal marker

The [replay](check_virtual_three.py) keeps the top-residue masks,
quotient product tests and 7 and 31 exception rules of
[ThreeSmallPower](ThreeSmallPower.md#finite-replay). It relaxes
two conditions that would require knowing the predecessor is a
real vertex.

* No test removes residue −1 at a prime dividing D. At a subsequent
  marker, if any, the usual zero test applies to the actual vertex.
* Residue 2 modulo 3 does not reserve the unique power of 3.
  A path may end its inspected markers there, even after an
  earlier power of 3. If another marker occurs it must give zero
  modulo 3. This requires an unused base 3.

Codes 1 and 2 give the current nonzero residue before a multiple
of 3, code 3 denotes the multiple itself, and codes 4 and 5 give
residues 1 and 2 after it. At most one path can have code at
least 3. After code 3 the next marker is still mandatory at
distance two if inspected, since this cost is forced and there
are at least 45 units left at the marked power of 3. The
projection of possible top residues at each prime and sorting
the three paths both preserve every actual triple. The product
congruence determines the parity of the next three bits and all
four choices are tried.

Run `python3 -B check_virtual_three.py` from this directory with
Python 3.10 or later. The [recorded run](virtual_three.log) gives

| b | First empty precision | Peak states |
| ---: | ---: | ---: |
| 4 | 111 | 7,387 |
| 8 | 126 | 24,656 |
| 16 | 87 | 2,635 |
| 32 | 121 | 3,702 |
| 64 | 160 | 3,163 |

All exclusions are inside the justified 206-bit window, proving
the bound. The replay verifies the finite steps of a written proof.
The cases b=1,2 are outside this certificate.
