# Large exponents cannot supply one another in bulk

Use natural logarithms. For a prime r let e_r be its positive
exponent, H_r=e_r log r and τ the divisor count. Put

    F(r)=√r τ(r−1) exp(10 (log log(3r))²).

Consider **any finite set G of distinct primes**, including 2 if
desired, with e_r≥F(r). Put E=Σ_G H_r. Then as E tends to infinity,

    Σ_{r,s∈G} ν_s(r^e_r+1) log s = o(E).                          (1)

There is no bound on the number, range or relative sizes of the
primes, or on how many times a payment can circle back. This
requires only the indicated exponents, without assuming perfectness.
The proof uses the classical rational abc theorem. The bound on
distinct payments below is independent of abc.

For a unitary perfect n choose any such G among its prime divisors.
Then **(1−o(1))E must come from outside G**, and that much must be
sent back outside. In particular

    log n ≥ (2−o(1))E.                                             (2)

Indeed the incoming log weight of G equals E plus log 2 if 2 is
included, by ∏(r^e_r+1)=2n. The total log output of the complementary
rows is at most log n−E+log 2. This also applies when G contains
the binary row, an arbitrary number of fixed primes with divergent
exponents and any very large exponents forced by common suppliers.

## Consequence for returning pairs

Use the nonexceptional pairs r,2r−1 of [PairFlow](PairFlow.md) in
dyadic bands [X,2X), h=log X. By (3) there, e_r≥√X exp(8h^0.01).
Discard also bases with τ(r−1)>h^5. There are O(X/h^4) such bases,
by counting divisors up to 2X and summing their multiples.
All remaining bases satisfy e_r≥F(r) for sufficiently large X.
Thus **even the high prime-power cycles** of that note carry o(E)
within any collection of these bases as E grows. The exceptional
reciprocal tail remains O((log T)^(−1.01)). An exceptional set
small in reciprocal weight need not be small in log height.

The same applies after adjoining all simple returning partners
p=2r−1 to the cut in a unitary perfect number. Their total height
is o(E) by e_r≥F(r) and distinctness. Payments from them and into
them are bounded by that height plus O(1). This conclusion includes
arbitrarily long cycles made solely of these bases and partners.
No quantitative application at the finite cutoff in OneWayPairs
is claimed. Neither (1) nor (2) excludes routes through other rows.

## A uniform estimate on one source

Write e=e_r, H=e log r. Work first as e→∞. For odd primes
s dividing r^e+1 set d=ord_s(r)/2. Then d|e with e/d odd,
s≡1 mod 2d and s divides r^d+1. Put L=log log e, V=exp(L²).
All but o(H) of the **distinct** prime weight log s satisfies

    d≥e/V,            s>d²/(log d)^4,           s>r.               (3)

For the first inequality discard d=e/g with g>V. At each d
the log weight is at most log(r^d+1)≤2d log r. Uniformly,

    Σ_{g|e, g>V} 1/g
       ≤ V^(−1/L) ∏_{q|e, q prime} (1−q^(−1+1/L))^(−1) = o(1).

In fact the first factor is 1/log e. For q≤log e the sum of
q^(−1+1/L) is O(log L) by Mertens since q^(1/L)≤exp(1).
For larger q use at most log e/log 2 factors, each term at most
exp(1)/log e. Taking logs gives a product at most L^O(1).

At a remaining d, the spacing 2d bounds the log weight of s up
to d²/(log d)^4 by O(d/(log d)^3 + log d). The second term is absorbed
since d≥e/V tends to infinity. Summing, log d∼log e and
Σ_{d|e} d≤e(1+log e) give o(H). The factor at 2 in the distinct
prime sum costs at most log 2.

Finally e²/(V² (log e)^4)>r for large e. When e≥r this follows
from V=e^o(1). Otherwise L≤log log(3r) and the threshold F(r)
gives the inequality directly. This proves (3). All little-oh
bounds are uniform over admissible r.

## Count the suppliers at the receiving end

Fix s. A retained supplier r is strictly below s, and for some
d dividing (s−1)/2 we have

    d ≤ √s (log s)²,        r^d ≡ −1 mod s.

For each d there are at most d possible r, by the root bound in
the field and r<s. There are at most τ(s−1) choices of d. The
number of retained suppliers is therefore at most

    √s (log s)² τ(s−1) = o(e_s)       for s∈G, as s→∞.

Multiplying by log s and summing over s∈G proves that retained
internal first copies have weight o(E). Finitely many small targets
cost O(1) first copies by r<s. In summing the discarded terms from
(3), sources with bounded e have bounded r and bounded total height,
so the uniform little-oh survives summation. Thus (1) already
holds for the radical of every successor, without abc.

## Repeated copies

The sole remaining input is the classical constant form of abc,
specialised to b+1. For fixed ε>0,

    b+1 < K_ε rad(b(b+1))^(1+ε).

For b=r^e the total weight of copies beyond the first is at most

    log(b+1)−log rad(b+1)
        ≤ ε log(b+1) + log r + O_ε(1).

This covers every extra copy at retained and discarded primes alike.
For fixed ε first let E grow. Since r is bounded whenever e is
bounded, distinctness gives Σ log r=o(E) and |G|=o(E). Hence
the total loss is at most εE+o_ε(E). Now let ε tend to zero.
This completes (1).

[HighCutABC.lean](HighCutABC.lean) checks precisely the displayed
abc input against the local compiled dependency from
[OpenAI's classical abc theorem](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Main.lean).
The [axiom output](high_cut_abc.log) lists only propext, Classical.choice
and Quot.sound. This checks the imported input and its specialisation.
The asymptotic argument here is written mathematics.

    cd ../abc-downstream/standalone
    lake env lean ../../wiki1052-dec23/HighCutABC.lean

[Local arithmetic checks](check_high_cut.py) test the root bound,
collision inequality and progression spacing ([output](high_cut.log)).
They do not verify the asymptotic deductions.
