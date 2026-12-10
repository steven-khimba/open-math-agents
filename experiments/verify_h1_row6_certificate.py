"""Replay Hargrave's exact Row6 square and cube gap certificates.

This checks the supplied certificate data and guards independently of Lean.
The mathematical soundness of the Row6 search is supplied by Row6Sound.
"""
import argparse
from hashlib import md5
from math import gcd
import re
from zipfile import ZipFile


TOKEN = re.compile(r"\s+|c\d+e\d+_s\d+|\.[UTAKO]|[0-9]+|[\[\](),]")
ARCHIVE_MD5 = "ba167e3a7842dff30c00317a25669a14"
CASES = ((3, 2, 5), (5, 2, 43), (11, 2, 35), (181, 2, 39), (3, 3, 4))


def tokens(source):
    index = 0
    while index < len(source):
        match = TOKEN.match(source, index)
        if not match:
            raise ValueError(f"Unrecognised certificate syntax at offset {index}")
        token = match[0]
        if not token.isspace():
            yield token
        index = match.end()


def expand(source, definitions):
    for token in tokens(source):
        if token in definitions:
            yield from expand(definitions[token], definitions)
        else:
            yield token


def lean_certificate(archive, prime, exponent):
    module = f"Row6Cert{prime}{exponent}"
    filename = re.compile(rf"lean/{module}(?:_[a-z]+)?\.lean")
    definitions = {}
    for name in archive.namelist():
        if filename.fullmatch(name):
            source = archive.read(name).decode()
            definitions.update(re.findall(r"^def (\w+) : Cert := (.+)$", source, re.M))
    return expand(definitions[f"cert_c{prime}e{exponent}"], definitions)


class Checker:
    def __init__(self, source, prime, exponent, gap_bits):
        self.tokens = iter(source)
        self.nodes = 0
        self.prime = prime
        self.initial_numerator = prime**exponent + 1
        self.inverse_gap = 1 << gap_bits

    def expect(self, expected):
        got = next(self.tokens)
        if got != expected:
            raise ValueError(f"Expected {expected}, found {got} at node {self.nodes}")

    def read_list(self):
        self.expect("[")
        result = []
        token = next(self.tokens)
        while token != "]":
            result.append(int(token))
            token = next(self.tokens)
            if token == "]":
                break
            if token != ",":
                raise ValueError(f"Invalid separator at node {self.nodes}")
            token = next(self.tokens)
        return tuple(result)

    def verify_node(self, roots, remaining, numerator, denominator, lower):
        self.nodes += 1
        token = next(self.tokens)
        if token == ".U":
            assert numerator > 2 * denominator
            return
        if token == ".T":
            power = 1 << lower.bit_length()
            assert lower >= 4
            tail_top, tail_bottom = power, power - 4
            for root in roots:
                start = max(lower, 2 * root - 1)
                tail_top *= start + 1
                tail_bottom *= start - 1
            tail_top *= (lower + 1) ** remaining
            tail_bottom *= (lower - 1) ** remaining
            assert numerator * tail_top * self.inverse_gap <= (
                (2 * self.inverse_gap - 1) * denominator * tail_bottom
            )
            return
        if token != "(":
            raise ValueError(f"Invalid constructor at node {self.nodes}: {token}")

        kind = next(self.tokens)
        if kind == ".O":
            obstruction = int(next(self.tokens))
            assert 1 < obstruction < lower and obstruction % 2 == 1
            assert self.initial_numerator % obstruction == 0
            assert obstruction % self.prime != 0
            assert gcd(obstruction, denominator) == 1
        elif kind == ".A":
            upper = int(next(self.tokens))
            witnesses = self.read_list()
            assert lower <= upper
            subset_products = [1]
            for root in roots:
                subset_products += [value * root for value in subset_products]
            for product in subset_products:
                for j in range(remaining + 1):
                    value = self.prime**j * product
                    while value - 1 < upper:
                        candidate = value - 1
                        if candidate >= lower and candidate != self.prime:
                            assert any(1 < f < candidate and candidate % f == 0
                                       for f in witnesses)
                        value *= 2
            self.verify_node(roots, remaining, numerator, denominator, upper)
        elif kind == ".K":
            subset = self.read_list()
            charge, binary_cost = int(next(self.tokens)), int(next(self.tokens))
            factor = (1 << binary_cost) * self.prime**charge
            for root in subset:
                assert root in roots
                factor *= root
            assert factor == lower + 1 and charge <= remaining
            new_roots = tuple(root for root in roots if root not in subset)
            if self.initial_numerator % lower:
                new_roots += (lower,)
            self.verify_node(new_roots, remaining - charge,
                             numerator * (lower + 1), denominator * lower, lower + 1)
            self.verify_node(roots, remaining, numerator, denominator, lower + 1)
        else:
            raise ValueError(f"Unknown constructor at node {self.nodes}: {kind}")
        self.expect(")")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive")
    args = parser.parse_args()
    with open(args.archive, "rb") as source:
        if md5(source.read()).hexdigest() != ARCHIVE_MD5:
            parser.error("unexpected Hargrave v6 archive checksum")
    with ZipFile(args.archive) as source:
        for prime, exponent, gap_bits in CASES:
            certificate = lean_certificate(source, prime, exponent)
            checker = Checker(certificate, prime, exponent, gap_bits)
            power = prime**exponent
            checker.verify_node((), exponent, power + 1, power, 3)
            assert next(checker.tokens, None) is None
            print(f"Verified {prime}^{exponent}, gap 2^-{gap_bits}: {checker.nodes:,} nodes",
                  flush=True)


if __name__ == "__main__":
    main()
