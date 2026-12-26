# The five solutions through forest defect twelve

For a unitary perfect number n, put a=v₂(n), X_p=p^v_p(n).
Start at 2 and follow every odd prime q whose entire X_q divides
the current X_p+1. The reached odd primes form the maximal
whole-power forest. Write V for their number and Δ=a+1−V.

**Computer-assisted classification.** If Δ≤12, the complete list is

| n | a | V | Δ | Odd transfer D |
|---:|---:|---:|---:|---:|
| 6 | 1 | 1 | 1 | 1 |
| 60 | 2 | 2 | 1 | 1 |
| 90 | 1 | 0 | 2 | 3 |
| 87360 | 6 | 4 | 3 | 1 |
| 146361946186458562560000 | 18 | 7 | 12 | 125 |

In particular a sixth solution would have Δ≥13. The same exclusion
holds for the simple forest stopped at every repeated prime, since
it has at most V vertices. The [earlier classification](../erdos1052-research/research/erdos1052/erdos1052-defect-four-classification-new.md)
addressed simple forest defect through four. This is a local written
proof with an exact Python certificate. No claim is made about
priority or external acceptance. The calculation leaves open the case Δ≥13.

## 1. Why it suffices to check 1≤a≤228

Odd n is impossible. The valuation at 2 in ∏(X_p+1)=2n
would require exactly one odd prime divisor. Its power X would
satisfy X+1=2X, impossible for X>1.

Use [DefectCarry](DefectCarry.md), with multipliers E₀ at 2 and E_v
elsewhere, product P≤2^Δ≤4096, and the positive polynomial f with
f(2)=2^a, f(1)=P−1. A nonzero term occurs at degree d≤3.

Let w denote the number of binary ones. For a polynomial h with
nonnegative integer coefficients let W(h)=1+Σ_i w([z^i]h).
Both addition and multiplication of nonnegative integers are
subadditive and submultiplicative respectively for w, by expanding
the bits and carrying. For a vertex with multiplier e, including
the seed, an upper bound for W in terms of child bounds B_i is

    d_e ∏ B_i + c_e,     d_e=w(e),    c_e=1+w(e−1)−w(e)≥0.

Indeed the nonconstant choices in ∏(1+f_i) have total weight
at most ∏ B_i−1. Multiplication by e costs a factor w(e) and the
separate term e−1 costs w(e−1). Shifting does not change this
bound. The inequality for c_e follows from e=(e−1)+1. Leaves
have bound 1+w(e−1) exactly.

The following finite relaxation gives W(f)≤216.

* List the distinct leaf multipliers e in increasing order with
  product at most 4096. Each 2e−1 is a prime power. Every multiplier
  in the forest and at 2 is coprime to every reached odd base, as
  its entire valuation was supplied on a chosen edge. Thus each new
  e is coprime to the product of the earlier 2e'−1. In the reverse
  direction the new base might divide an earlier multiplier. Allowing
  that possibility enlarges the search.
* Start with one coordinate 1+w(e−1) per leaf. Allow any further
  multipliers e≥2 coprime to all leaf powers, provided the whole
  product stays at most 4096. At each step choose any coordinate t
  and replace it by d_e t+c_e. A multiplier 1 acts as the identity.
  Stop at any time and maximise the product of coordinates.
* To see coverage, process a real tree from the leaves upwards.
  If the current product of descendant coordinates is tR, updating
  one of them gives (d_e t+c_e)R≥d_e tR+c_e, since R≥1.
  This also works for the seed, which combines all roots. Sorting
  the resulting coordinates loses no options. The functions
  `leaves` and `grow` in [the checker](classify_defect.py) implement
  precisely this relaxation. With no leaves V=0 and a≤11 directly.

Now split the coefficients of f into their individual binary ones.
There are at most 215 powers, and some power is at position at
most d+11≤14 because every coefficient is below 4096. Combining
equal powers until only the bit 2^a remains takes at most 214
combinations. Following the low bit through these combinations
gives a≤14+214=228.

## 2. Enumerating reached powers

For each a from 1 to 228, start with the prime-power factors of
2^a+1. A pending payment q^j has exactly two possible treatments.

* Follow it as X_q=q^j. This requires no earlier transfer to q.
  Insert the maximal odd prime-power factors of X_q+1 as separate
  payments and add v₂(X_q+1)−1 to the running excess E.
* Leave it out, multiplying D by q^j.

If another payment arrives at a reached base, reject. The identity
∏(X_p+1)=2n precludes a second supplier there. A followed power
has smaller children, and each pending payment is processed in a
fixed order. The nondecreasing product D·2^E equals P at completion,
so branches above 4096 can be discarded. At completion require

    Δ = E + b,     b=⌈log₂ D⌉,     b=0 when D=1.

Indeed the remaining powers must have abundance 2^b/D with b
their total two-adic cost. This follows by cancellation. Their
abundance is at least 1 and strictly below 2 because the binary
factor contributes more than 1. The only possible b is as stated.
This stage visits 10,510 states and passes 82 forests to the next
stage. Some are only provisionally maximal.

## 3. Exhausting the remaining prime powers

The remaining target is a reduced fraction u/v, initially 2^b/D.
Choose the odd full powers x in strictly increasing order. When
u/v>1, at most b powers remain since each costs at least one.
For the smallest remaining x we have

    1+1/x ≤ u/v ≤ (1+1/x)^b.

This gives x≥⌈v/(u−v)⌉. For x>b the binomial theorem and the
geometric series give (1+1/x)^b≤1/(1−b/x), so x≤b+bv/(u−v).
The upper bound also covers x≤b. Check the original upper
inequality directly and stop when it fails, since its right side
decreases with x. With b=1 only x=v/(u−v) can work.

Use distinct bases disjoint from the forest. Every prime of D
must occur among the residual bases and must be repeated, since
the maximal forest would have followed a sole payment. The
denominator v divides the product of the remaining full powers.
Thus its prime divisors must also occur among the remaining bases.
The union of these requirements must fit in the remaining cost b.
After choosing x subtract t=v₂(x+1) from b and reduce the target
to (u x)/(v(x+1)). The target must equal 1 precisely when all
cost is spent. The procedure tests 8,600 recursive states, with
largest recorded upper limit 40,405. All candidate powers and
denominators are factored by exact trial division.

For each survivor the program checks the original integer product
identity and recomputes the maximal reached set from the full
factorisation. The five entries in the table are the only survivors.

## Reproduction and trust boundary

Run `python3 classify_defect.py` from this directory. The standard
library suffices. [Recorded output](defect_twelve.log). The
[2,019 factorisations](defect_whole_factors.txt) include the
successor of every prime power encountered in their own entries.
The [prime certificate](defect_primes.txt) supplies full p−1
factorisations in dependency order. Starting at 2, the checker
finds a residue g with g^(p−1)=1 and g^((p−1)/q)≠1 modulo p for
every prime q dividing p−1. Its order is p−1, proving primality.
All factor products are multiplied back. No probabilistic primality
test enters the verification.

To regenerate the two tables with PARI/GP, run

```sh
gp -q -f -s 256M defect_factor.gp > defect_whole_factors.txt
python3 make_defect_primes.py | gp -q -f -s 256M > defect_primes.txt
python3 classify_defect.py
```

The check relies on the written reductions and correctness of the
enumeration. The [Lean carry checks](DefectCarry.lean) cover local
lemmas only. They do not certify the finite classification.
