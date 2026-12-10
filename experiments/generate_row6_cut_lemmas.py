"""Generate compositional Lean checks for a reached Row6 certificate subtree.

The input is Mason Hargrave's checksum-pinned v6 archive.  The parser expands
the exact archived certificate, propagates the checker's state to every node,
and numbers nodes in deterministic postorder.  The generated Lean proof gives
each node its own certificate definition and check theorem, so no theorem asks
the kernel to normalise an already-proved child tree.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from hashlib import md5
from pathlib import Path
import re
import sys
from zipfile import ZipFile


sys.set_int_max_str_digits(0)

ARCHIVE_MD5 = "ba167e3a7842dff30c00317a25669a14"
TOKEN = re.compile(r"\s+|c\d+e\d+_s\d+|\.[UTAKO]|[0-9]+|[\[\](),]")


def tokens(source: str):
    index = 0
    while index < len(source):
        match = TOKEN.match(source, index)
        if not match:
            raise ValueError(f"unrecognised certificate syntax at offset {index}")
        token = match[0]
        if not token.isspace():
            yield token
        index = match.end()


def expand(source: str, definitions: dict[str, str]):
    for token in tokens(source):
        if token in definitions:
            yield from expand(definitions[token], definitions)
        else:
            yield token


def archive_certificate(archive: ZipFile, prime: int, exponent: int):
    module = f"Row6Cert{prime}{exponent}"
    filename = re.compile(rf"lean/{module}(?:_[a-z]+)?\.lean")
    definitions: dict[str, str] = {}
    for name in archive.namelist():
        if filename.fullmatch(name):
            source = archive.read(name).decode()
            definitions.update(re.findall(r"^def (\w+) : Cert := (.+)$", source, re.M))
    root = f"cert_c{prime}e{exponent}"
    if root not in definitions:
        raise ValueError(f"archive does not define {root}")
    return expand(definitions[root], definitions)


State = tuple[tuple[int, ...], int, int, int, int]


@dataclass
class Node:
    number: int
    kind: str
    state: State
    args: tuple
    children: tuple["Node", ...]
    size: int


class Parser:
    def __init__(self, source, prime: int, exponent: int):
        self.source = iter(source)
        self.prime = prime
        self.exponent = exponent
        self.initial_numerator = prime**exponent + 1
        self.nodes: list[Node] = []

    def expect(self, expected: str):
        got = next(self.source)
        if got != expected:
            raise ValueError(f"expected {expected}, found {got}")

    def read_list(self) -> tuple[int, ...]:
        self.expect("[")
        result: list[int] = []
        token = next(self.source)
        while token != "]":
            result.append(int(token))
            token = next(self.source)
            if token == "]":
                break
            if token != ",":
                raise ValueError(f"invalid list separator {token}")
            token = next(self.source)
        return tuple(result)

    def add(self, kind: str, state: State, args=(), children=()) -> Node:
        size = 1 + sum(child.size for child in children)
        node = Node(len(self.nodes), kind, state, tuple(args), tuple(children), size)
        self.nodes.append(node)
        return node

    def parse_node(self, state: State) -> Node:
        roots, remaining, numerator, denominator, lower = state
        token = next(self.source)
        if token in (".U", ".T"):
            return self.add(token[1], state)
        if token != "(":
            raise ValueError(f"invalid constructor {token}")
        kind = next(self.source)
        if kind == ".O":
            obstruction = int(next(self.source))
            node = self.add("O", state, (obstruction,))
        elif kind == ".A":
            upper = int(next(self.source))
            witnesses = self.read_list()
            child = self.parse_node((roots, remaining, numerator, denominator, upper))
            node = self.add("A", state, (upper, witnesses), (child,))
        elif kind == ".K":
            subset = self.read_list()
            charge = int(next(self.source))
            binary_cost = int(next(self.source))
            new_roots = tuple(root for root in roots if root not in subset)
            if self.initial_numerator % lower:
                new_roots += (lower,)
            included = self.parse_node(
                (new_roots, remaining - charge, numerator * (lower + 1),
                 denominator * lower, lower + 1)
            )
            excluded = self.parse_node((roots, remaining, numerator, denominator, lower + 1))
            node = self.add("K", state, (subset, charge, binary_cost), (included, excluded))
        else:
            raise ValueError(f"unknown constructor {kind}")
        self.expect(")")
        return node


def lean_list(values: tuple[int, ...]) -> str:
    return "[" + ", ".join(map(str, values)) + "]"


def state_args(state: State) -> str:
    roots, remaining, numerator, denominator, lower = state
    return f"{lean_list(roots)} {remaining} {numerator} {denominator} {lower}"


def cert_expression(node: Node) -> str:
    if node.kind in ("U", "T"):
        return f".{node.kind}"
    if node.kind == "O":
        return f"(.O {node.args[0]})"
    if node.kind == "A":
        upper, witnesses = node.args
        return f"(.A {upper} {lean_list(witnesses)} cert_{node.children[0].number})"
    subset, charge, binary_cost = node.args
    return (f"(.K {lean_list(subset)} {charge} {binary_cost} "
            f"cert_{node.children[0].number} cert_{node.children[1].number})")


def theorem(node: Node) -> str:
    target = f"check Pc cert_{node.number} {state_args(node.state)} = true"
    if node.kind in ("U", "T", "O"):
        proof = "by decide"
    elif node.kind == "A":
        child = node.children[0]
        proof = f"check_A_compose (by decide) cert_{child.number}_ok"
    else:
        included, excluded = node.children
        proof = (f"check_K_compose (by decide) cert_{included.number}_ok "
                 f"cert_{excluded.number}_ok")
    return f"theorem cert_{node.number}_ok : {target} := {proof}"


def select_subtree(nodes: list[Node], root: Node, limit: int | None) -> Node:
    if limit is None or root.size <= limit:
        return root
    candidates = (node for node in nodes if node.size <= limit)
    return max(candidates, key=lambda node: (node.size, node.number))


HEADER = """import Row6Checker

/-! Generated by `generate_row6_cut_lemmas.py` from checksum-pinned Hargrave v6 data. -/

namespace Row6GeneratedCut

open Row6

def Pc : Params := ⟨__PRIME__, __EXPONENT__, 2 ^ __GAP_BITS__⟩

theorem check_A_compose {P : Params} {upper : Nat} {witnesses : List Nat}
    {child : Cert} {roots : List Nat} {remaining numerator denominator lower : Nat}
    (hlocal : (decide (lower ≤ upper) &&
      candOk P roots remaining lower upper witnesses) = true)
    (hchild : check P child roots remaining numerator denominator upper = true) :
    check P (.A upper witnesses child) roots remaining numerator denominator lower = true := by
  obtain ⟨hlower, hcand⟩ := Bool.and_eq_true_iff.mp hlocal
  simp only [check, Bool.and_eq_true]
  exact ⟨⟨hlower, hcand⟩, hchild⟩

theorem check_K_compose {P : Params} {subset : List Nat} {charge binaryCost : Nat}
    {included excluded : Cert} {roots : List Nat}
    {remaining numerator denominator lower : Nat}
    (hlocal : ((2 ^ binaryCost * (P.z ^ charge * ThmA.lprod subset) == lower + 1) &&
      subset.all (fun root => roots.contains root) && decide (charge ≤ remaining)) = true)
    (hincluded : check P included
      (roots.filter (fun root => !subset.contains root) ++
        (if (P.z ^ P.e + 1) % lower == 0 then [] else [lower]))
      (remaining - charge) (numerator * (lower + 1)) (denominator * lower)
      (lower + 1) = true)
    (hexcluded : check P excluded roots remaining numerator denominator (lower + 1) = true) :
    check P (.K subset charge binaryCost included excluded)
      roots remaining numerator denominator lower = true := by
  have houter := Bool.and_eq_true_iff.mp hlocal
  have hguards := Bool.and_eq_true_iff.mp houter.1
  simp only [check, Bool.and_eq_true]
  exact ⟨⟨⟨⟨hguards.1, hguards.2⟩, houter.2⟩, hincluded⟩, hexcluded⟩

"""


def emit(output: Path, nodes: list[Node], selected: Node, prime: int,
         exponent: int, gap_bits: int):
    first = selected.number - selected.size + 1
    chosen = nodes[first:selected.number + 1]
    with output.open("w") as target:
        target.write(HEADER.replace("__PRIME__", str(prime))
                     .replace("__EXPONENT__", str(exponent))
                     .replace("__GAP_BITS__", str(gap_bits)))
        target.write(f"-- Original postorder nodes {first} through {selected.number}; "
                     f"{selected.size} reached nodes.\n\n")
        for node in chosen:
            target.write(f"def cert_{node.number} : Cert := {cert_expression(node)}\n")
            target.write(theorem(node) + "\n\n")
        target.write(f"theorem selected_cut_ok : check Pc cert_{selected.number} "
                     f"{state_args(selected.state)} = true := cert_{selected.number}_ok\n\n")
        target.write("#print axioms selected_cut_ok\n\nend Row6GeneratedCut\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--prime", type=int, default=5)
    parser.add_argument("--exponent", type=int, default=2)
    parser.add_argument("--gap-bits", type=int, default=43)
    parser.add_argument("--max-subtree-nodes", type=int)
    args = parser.parse_args()

    if md5(args.archive.read_bytes()).hexdigest() != ARCHIVE_MD5:
        parser.error("unexpected Hargrave v6 archive checksum")
    with ZipFile(args.archive) as archive:
        source = archive_certificate(archive, args.prime, args.exponent)
        cert_parser = Parser(source, args.prime, args.exponent)
        power = args.prime ** args.exponent
        root = cert_parser.parse_node(((), args.exponent, power + 1, power, 3))
        if next(cert_parser.source, None) is not None:
            raise ValueError("unconsumed certificate tokens")

    selected = select_subtree(cert_parser.nodes, root, args.max_subtree_nodes)
    emit(args.output, cert_parser.nodes, selected, args.prime, args.exponent, args.gap_bits)
    print(f"parsed {root.size:,} nodes; emitted reached subtree {selected.number} "
          f"with {selected.size:,} nodes to {args.output}")


if __name__ == "__main__":
    main()
