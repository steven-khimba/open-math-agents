"""Check the exact rounded states after discounting a passive root group."""


def ceiling(numerator, denominator):
    return (numerator + denominator - 1) // denominator


def main():
    cases = 0
    for charge in (1, 3, 9):
        for span in range(4, 26):
            full = charge * 2**span
            for deficit in range(1, min(64, full // 4), 2):
                group = full - deficit
                assert group > 1 and group % 2
                for other in range(1, 14, 2):
                    h = charge * other
                    exponent = 0
                    while 2**(exponent + 1) * deficit <= group:
                        exact = ceiling(2**(exponent + span), group * other)
                        expected = (
                            2**exponent + 1 if h == 1
                            else ceiling(2**exponent, h)
                        )
                        assert exact == expected
                        exponent += 1
                        cases += 1
    print(f"{cases} exact quotient states checked after passive-group removal")


if __name__ == "__main__":
    main()
