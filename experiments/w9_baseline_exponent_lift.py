"""Finite two-adic reduction after the analytic bound f < 2^140."""
def v2(n):
    assert n > 0
    return (n & -n).bit_length() - 1


def logarithm_in_progression(base, target, precision):
    """Solve base^k = target at a 2-power precision for base=1 mod 4."""
    valuation = v2(base - 1)
    assert 2 <= valuation < precision
    if (target - 1) % (1 << valuation):
        return None
    modulus = 1 << precision
    power, step, exponent = 1, base % modulus, 0
    for bit in range(precision - valuation):
        if (power - target) % (1 << (valuation + bit + 1)):
            exponent += 1 << bit
            power = power * step % modulus
        step = step * step % modulus
    assert power == target % modulus
    period = 1 << (precision - valuation)
    assert pow(base, exponent, modulus) == target % modulus
    assert pow(base, period // 2, modulus) != 1
    assert pow(base, period, modulus) == 1
    return exponent, period


def surviving_classes(bound_bits, valuation_bound):
    """Return possible progressions for V >= valuation_bound, f < 2^bound_bits."""
    survivors = []
    for c in range(1, bound_bits + 1):
        for i in range(4):
            d = 2**c * 3**i
            a, target, precision = d + 1, 1 - d, c + valuation_bound
            if c >= 2:
                phase = logarithm_in_progression(a, target, precision)
            else:
                quotient = target * pow(a, -1, 1 << precision)
                phase = logarithm_in_progression(a*a, quotient, precision)
                if phase:
                    phase = (2 * phase[0] + 1, 2 * phase[1])
            if phase:
                first, period = phase
                first = first or period
                if first < (1 << bound_bits):
                    survivors.append((c, i, first, period))
    return survivors


def remaining_baselines():
    """If V<160, f>10007, then c+d<160 and H_f's dyadic cost exceeds 320."""
    modulus = 1 << 320
    q_states = set()
    for c in range(1, 74):
        for d in range(1, 160 - c):
            for i in range(4):
                for v in range(4 - i):
                    s = 2**d * 3**v - 1
                    q = 2**c * 3**i * s - 1
                    if q >= 5 and s > 3:
                        q_states.add((q, c))
    survivors = []
    for q, c in sorted(q_states):
        # q^f+q+2 = 3^w 2^m (q+1), so q*(q^2)^k = -q-2 modulo 2^320.
        phase = logarithm_in_progression(q*q, (-q - 2) * pow(q, -1, modulus), 320)
        if phase is None:
            continue
        exponent, period = phase
        assert 2 * period >= 2**73
        f = 2 * exponent + 1
        if 10007 < f < 2**73 and (f + 1) % 2**c == 0:
            survivors.append((q, c, f))
    return len(q_states), survivors


def main():
    assert 44**6 * 48 < 10**12
    assert 2 * 30**8 * 5**6 < 10**17
    assert 10**32 * 141**4 < 2**140
    for bits, v_bound, next_bits in ((140, 256, 74), (74, 160, 73), (73, 160, 73)):
        survivors = surviving_classes(bits, v_bound)
        print(f"f < 2^{bits}: V >= {v_bound} has {len(survivors)} surviving classes")
        assert not survivors, survivors
        # Both subcases give q < 27*2^V: use q+1 directly when c+d<=V,
        # and H_f(q)>q^(f-1)/2 when c+d>V.
        # log(q)<V+4 and log(log(q))<7 for the bounds in this replay.
        log_q_upper = v_bound + 4
        one_plus_log_b_upper = bits + 9
        assert 2 + 2 * 10**17 * one_plus_log_b_upper * log_q_upper < 2**next_bits
        print(f"Real logarithmic form then gives f < 2^{next_bits}")
    tested, survivors = remaining_baselines()
    print(f"Baseline modular screen: {tested} cases and {len(survivors)} surviving classes")
    assert not survivors, survivors


if __name__ == "__main__":
    main()
