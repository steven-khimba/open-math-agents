#!/usr/bin/env python3
"""Check the integrity and expected contents of the combined-paper evidence.

This performs no network access and does not invoke Lean.
"""

from __future__ import annotations

import hashlib
from pathlib import Path
import zipfile


ROOT = Path(__file__).resolve().parent
RELEASES = ROOT / "releases"

EXPECTED = {
    "WeakHall-v1.0.0.zip": "b449290244a6f27d72c8879da6cc903b78beb1d81a85593ccc5e4c27f7d3d853",
    "Erdos936-v1.0.0.zip": "21e5316054039830d8c5c9ab309c0335a07c56f106eaca5f26500b716f7e4b7b",
    "Erdos935-v1.0.0.zip": "ef9a3222186271ed7f278d1a21fef7f42de5d5b0462bd0842dd834fd1bdebc3d",
    "Erdos367-v1.0.0.zip": "e261c4368e532b7811f7cbf0eae9a98502723f165fc668056be8d62a864a16ef",
    "Erdos137-v1.0.0.zip": "23dd5e74b80542971e0fa3b44fdb9ef2e9aa65ca9fa6ddc40ac121b97aca1258",
    "Erdos393-v1.0.0.zip": "f0dc8323627f7f5d3038ffb003bff3c846989852a4211a856bd1a7f98231655b",
}

STANDARD_AXIOMS = "[propext, Classical.choice, Quot.sound]"

CHECKS = {
    "WeakHall-v1.0.0.zip": {
        "WeakHall/WeakHall.lean": [
            "theorem weak_hall_conjecture",
            "theorem eventual_gap",
        ],
        "WeakHall/verification/proof.log": [
            "'Hall.weak_hall_conjecture' depends on axioms: " + STANDARD_AXIOMS,
            "'Hall.eventual_gap' depends on axioms: " + STANDARD_AXIOMS,
            "All three declarations passed the axiom audit.",
        ],
        "WeakHall/verification/statement.log": [
            "'ReferenceCheck.Hall.same_statement' depends on axioms: " + STANDARD_AXIOMS,
        ],
        "WeakHall/verification/sources.log": [
            "All 507 Git blobs match openai/math at 0a7d702ba75db81ba09de7600adeefcd637588c1.",
        ],
        "WeakHall/LICENSE": [],
        "WeakHall/NOTICE": [],
        "WeakHall/OPENAI-LICENSE": [],
    },
    "Erdos936-v1.0.0.zip": {
        "Erdos936/standalone/D936.lean": [
            "theorem two_pow_add_one",
            "theorem two_pow_sub_one",
            "theorem factorial_add_one",
            "theorem factorial_sub_one",
        ],
        "Erdos936/standalone/D936.log": [
            "'Erdos936.erdos_936.variants.two_pow_add_one' depends on axioms: " + STANDARD_AXIOMS,
            "'Erdos936.erdos_936.variants.two_pow_sub_one' depends on axioms: " + STANDARD_AXIOMS,
            "'Erdos936.erdos_936.variants.factorial_add_one' depends on axioms: " + STANDARD_AXIOMS,
            "'Erdos936.erdos_936.variants.factorial_sub_one' depends on axioms: " + STANDARD_AXIOMS,
        ],
        "Erdos936/standalone/CompareD936.log": [
            "'Copy936.two_pow_add_one' depends on axioms: " + STANDARD_AXIOMS,
            "'Copy936.factorial_sub_one' depends on axioms: " + STANDARD_AXIOMS,
        ],
        "Erdos936/LICENSE": [],
        "Erdos936/NOTICE": [],
    },
    "Erdos935-v1.0.0.zip": {
        "Erdos935/All935.lean": [
            "namespace Erdos935.erdos_935.parts",
            "theorem i :",
            "theorem ii :",
            "theorem iii :",
        ],
        "Erdos935/All935.log": [
            "'Erdos935.erdos_935.parts.i' depends on axioms: " + STANDARD_AXIOMS,
            "'Erdos935.erdos_935.parts.ii' depends on axioms: " + STANDARD_AXIOMS,
            "'Erdos935.erdos_935.parts.iii' depends on axioms: " + STANDARD_AXIOMS,
        ],
        "Erdos935/Compare935.log": [
            "'Compare935.part_i' depends on axioms: " + STANDARD_AXIOMS,
            "'Compare935.part_iii' depends on axioms: " + STANDARD_AXIOMS,
        ],
        "Erdos935/LICENSE": [],
        "Erdos935/NOTICE": [],
        "Erdos935/OPENAI-LICENSE": [],
        "Erdos935/Pell-LICENSE": [],
    },
    "Erdos367-v1.0.0.zip": {
        "Erdos367/Erdos367.lean": [
            "theorem integer_bound",
            "theorem erdos_367.parts.i",
        ],
        "Erdos367/Transfer367.lean": ["theorem product_bound"],
        "Erdos367/Audit.log": [
            "'Erdos367.product_bound' depends on axioms: " + STANDARD_AXIOMS,
            "'Erdos367.erdos_367.parts.i' depends on axioms: " + STANDARD_AXIOMS,
        ],
        "Erdos367/Compare367.log": [
            "'Check367.same' depends on axioms: " + STANDARD_AXIOMS,
        ],
        "Erdos367/LICENSE": [],
        "Erdos367/NOTICE": [],
        "Erdos367/OPENAI-LICENSE": [],
        "Erdos367/Pell-LICENSE": [],
    },
    "Erdos137-v1.0.0.zip": {
        "Erdos137/Result137.lean": [
            "theorem multiple_powerful_factors",
            "theorem inclusive",
            "theorem finite_powerful_blocks",
        ],
        "Erdos137/Result137.log": [
            "'Erdos137.erdos_137.variants.multiple_powerful_factors' depends on axioms: " + STANDARD_AXIOMS,
            "'Erdos137.erdos_137.variants.inclusive' depends on axioms: " + STANDARD_AXIOMS,
            "'Erdos137.erdos_137.variants.finite_powerful_blocks' depends on axioms: " + STANDARD_AXIOMS,
        ],
        "Erdos137/Compare137.log": [
            "'exactType137' depends on axioms: " + STANDARD_AXIOMS,
        ],
        "Erdos137/LICENSE": [],
        "Erdos137/NOTICE": [],
        "Erdos137/NOTICE137.md": [],
        "Erdos137/OPENAI-LICENSE": [],
    },
    "Erdos393-v1.0.0.zip": {
        "Erdos393/Erdos393.lean": [
            "theorem erdos_393",
            "theorem finite_width_one",
        ],
        "Erdos393/Audit.log": [
            "'Erdos393.erdos_393' depends on axioms: " + STANDARD_AXIOMS,
            "'Erdos393.finite_width_one' depends on axioms: " + STANDARD_AXIOMS,
        ],
        "Erdos393/Compare393.log": [
            "'Check393.same' depends on axioms: " + STANDARD_AXIOMS,
            "'Check393.sameOne' depends on axioms: " + STANDARD_AXIOMS,
        ],
        "Erdos393/LICENSE": [],
        "Erdos393/NOTICE": [],
        "Erdos393/OPENAI-LICENSE": [],
    },
}


def fail(message: str) -> None:
    raise SystemExit("evidence check failed: " + message)


def digest(path: Path) -> str:
    value = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            value.update(block)
    return value.hexdigest()


if set(EXPECTED) != set(CHECKS):
    fail("internal archive inventory mismatch")

manifest = (ROOT / "SHA256SUMS").read_text().splitlines()
if sorted(manifest) != sorted(f"{h}  releases/{n}" for n, h in EXPECTED.items()):
    fail("SHA256SUMS does not match the pinned archive inventory")
if {p.name for p in RELEASES.glob("*.zip")} != set(EXPECTED):
    fail("unexpected archive inventory")

for archive_name, expected_digest in EXPECTED.items():
    archive_path = RELEASES / archive_name
    if not archive_path.is_file():
        fail(f"missing {archive_name}")
    actual_digest = digest(archive_path)
    if actual_digest != expected_digest:
        fail(f"SHA-256 mismatch for {archive_name}: {actual_digest}")
    with zipfile.ZipFile(archive_path) as archive:
        corrupt = archive.testzip()
        if corrupt is not None:
            fail(f"corrupt member {corrupt!r} in {archive_name}")
        names = set(archive.namelist())
        for member, needles in CHECKS[archive_name].items():
            if member not in names:
                fail(f"missing {member} in {archive_name}")
            data = archive.read(member)
            if b"/Users/" in data:
                fail(f"personal absolute path in {member}")
            try:
                text = data.decode("utf-8")
            except UnicodeDecodeError:
                fail(f"expected text file is not UTF-8: {member}")
            for needle in needles:
                if needle not in text:
                    fail(f"missing expected text {needle!r} in {member}")
    print(f"verified {archive_name} {actual_digest}")

total_bytes = sum((RELEASES / name).stat().st_size for name in EXPECTED)
print(f"all six evidence archives verified ({total_bytes} bytes)")
