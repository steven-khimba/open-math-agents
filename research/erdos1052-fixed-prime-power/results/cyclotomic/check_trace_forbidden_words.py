"""Exact carry automata for forbidden sum and difference words of prime rays."""

MODULUS = 15
WORDS = {
    1: ("0011000101000", "0101000010000"),
    -1: ("010010100111010011", "101101011000101100"),
}


def prefixes(residue, digit):
    target = (2 * residue + digit) % MODULUS
    if digit == 1 or target % 3 == 0 and target % 5 not in (3, 4):
        yield target


def propagate(states, sign, output_digit):
    carries = (0, 1) if sign == 1 else (-1, 0)
    successors = set()
    for first, second, carry in states:
        for first_digit in (0, 1):
            for second_digit in (0, 1):
                next_carry = 2 * carry + output_digit - first_digit - sign * second_digit
                if next_carry in carries:
                    successors.update(
                        (next_first, next_second, next_carry)
                        for next_first in prefixes(first, first_digit)
                        for next_second in prefixes(second, second_digit)
                    )
    return successors


def replay(sign, word):
    carries = (0, 1) if sign == 1 else (-1, 0)
    states = {
        (first, second, carry)
        for first in range(MODULUS)
        for second in range(MODULUS)
        for carry in carries
    }
    counts = [len(states)]
    for digit in word:
        states = propagate(states, sign, int(digit))
        counts.append(len(states))
    return counts


def main():
    for sign, words in WORDS.items():
        name = "sum" if sign == 1 else "difference"
        for word in words:
            counts = replay(sign, word)
            assert counts[-1] == 0
            print(f"{name} {word}: {counts}")


if __name__ == "__main__":
    main()
