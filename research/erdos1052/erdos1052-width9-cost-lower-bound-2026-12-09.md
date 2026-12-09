# Width nine: a much stronger lower bound on the fixed set's dyadic cost (2026-12-09)

`erdos1052-width9-two-three-repeats.md` establishes, by exact deficit and
forest checks, that

    C_S >= 11

for any surviving width-nine fixed set, and concludes that at least one of
the five fixed rows is high.  The same identity gives far more once one uses
the size of the rows in the all-high three-singleton configuration.

## The identity

For the fixed set `S` of five rows with bases `x, y, z, a, b` and row
exponents `f_x, f_y, f_z, e, g`,

    A_S D_S = 2^{C_S},
    A_S = prod_{q in S} (1 + 1/q^{e_q}),
    D_S = prod_{q in S} q^{d_q}   (d_q = remaining capacity, d_q >= 0),

where `C_S` is the total dyadic cost.  This is the identity used in
`erdos1052-width9-baseline-8191-excluded-2026-12-09.md`, where it gives

    D_S = x^{f_x-k} y^{f_y-l} z^{f_z-j} a^{e-u-v} b^{g-w-i}.

## The bound

`A_S > 1`, so `D_S < 2^{C_S}`, and `D_S` is an integer, so
`D_S <= 2^{C_S} - 1`.  Hence

    A_S >= 2^{C_S} / (2^{C_S} - 1) = 1 + 1/(2^{C_S} - 1).

In the all-high three-singleton configuration every base is at least `127`
(the note proves all three Mersenne bases are at least `127`, and each
non-Mersenne branching base exceeds its baseline recipient), and every row
exponent is prime and `7 (mod 8)`, hence at least `7`.  Therefore

    A_S <= (1 + 1/127^7)^5 = 1.0000000000000093...

and so

    2^{C_S} - 1 >= 1/(A_S - 1) >= 127^7 / 5 = 106575172033100.2,

which forces

    C_S >= 47.

Checked directly: `C_S = 46` is infeasible (it would need
`A_S >= 1.0000000000000142`, above the available `1.0000000000000093`), while
`C_S = 47` is feasible.

Equivalently the exterior input product satisfies

    1.407 * 10^14  <=  D_S  <=  2^{C_S} - 1.

## Scope and honesty

* This is a lower bound on the fixed set's total dyadic cost, not an
  exclusion.  In the width-nine family `a -> infinity`, so `C_S >= 47` is a
  constraint on the configuration (`C_S = T_x + T_y + T_z + alpha + beta`,
  the Mersenne indices plus the two branching costs), not a contradiction.
* It uses only `A_S D_S = 2^{C_S}`, the integrality of `D_S`, and the two
  bounds "bases at least 127" and "exponents at least 7".  Both are quoted
  from `erdos1052-width9-three-singleton-arithmetic.md`.
* The improvement over the recorded `C_S >= 11` is real but modest in
  effect: it does not exclude any configuration by itself.
