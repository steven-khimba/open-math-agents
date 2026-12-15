#!/usr/bin/env python3
"""Temporary-output tests for the certified 177-item a55 frontier generator."""

from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
from subprocess import PIPE, run
import sys
import tempfile


if sys.flags.optimize != 0:
    raise RuntimeError("certified derived 177 self-test refuses optimised Python")


DIRECTORY = Path(__file__).resolve().parent
GENERATOR_PATH = DIRECTORY / "erdos1052-a55-certified-derived-177-frontier.py"
GENERATOR_SHA256 = "38097b32b07e4a420eadd14f4742c1f25f163970f561c6ea7e4a88af5275d5df"
EXPECTED_REAL_FILE_SHA256 = (
    "c718787b4b3bf150ec3b5f300c8db986591b9d2262aa8f657a6245029cd6309f"
)
EXPECTED_REAL_DIGEST = "3e09bc69966705b5e138bdb3b993700b18d33fec2b1224255db0464b218963af"


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def load_generator():
    require(sha256(GENERATOR_PATH.read_bytes()).hexdigest() == GENERATOR_SHA256,
            "pinned generator changed")
    specification = spec_from_file_location("a55_177_generator_tested", GENERATOR_PATH)
    require(specification is not None and specification.loader is not None,
            "cannot load generator")
    module = module_from_spec(specification)
    specification.loader.exec_module(module)
    return module


def fake_certificate(specification):
    return {
        "name": specification["name"],
        "script": specification["script"].name,
        "script_sha256": specification["script_sha256"],
        "note": specification["note"].name,
        "note_sha256": specification["note_sha256"],
        "proof_sha256": specification["proof_sha256"],
        "exit_status": 0,
        "stdout_sha256": sha256(
            (specification["expected_final_line"] + "\n").encode("utf-8")
        ).hexdigest(),
        "final_line": specification["expected_final_line"],
    }


def expect_error(function, text):
    try:
        function()
    except ValueError as error:
        require(text in str(error), f"wrong rejection: {error}")
    else:
        raise AssertionError(f"expected rejection containing: {text}")


def main():
    generator = load_generator()
    source_before = generator.SOURCE_PATH.read_bytes()
    audit = generator.load_module(
        "a55_177_test_audit", generator.AUDIT_PATH, generator.AUDIT_SHA256)
    branch_before = audit.snapshot_bundle(audit.BRANCH_ROOT)
    with tempfile.TemporaryDirectory(prefix="a55-derived-177-test-") as name:
        root = Path(name)
        output = root / "derived-177.json"
        artefact, output_sha256 = generator.generate(output, fake_certificate)
        require(output.exists() and not output.is_symlink(), "output was not created")
        require(output.stat().st_mode & 0o222 == 0, "output is writable")
        require(sha256(output.read_bytes()).hexdigest() == output_sha256,
                "reported output hash differs")
        decoded = json.loads(output.read_text(encoding="ascii"))
        require(decoded == artefact, "canonical output does not decode to artefact")
        require(decoded["schema"] ==
                "erdos1052-a55-certified-derived-frontier-177-v1",
                "schema changed")
        require(decoded["status"] == "non_executable_research_artefact",
                "status changed")
        require(decoded["scope"]["execution_prohibited"] is True,
                "execution prohibition changed")
        require(decoded["source"]["work_items"] == 189, "source count changed")
        require(decoded["source"]["artefact_sha256"] == generator.SOURCE_SHA256 and
                decoded["source"]["artefact_digest"] == generator.SOURCE_DIGEST and
                decoded["source"]["work_sha256"] == generator.SOURCE_WORK_SHA256,
                "source bindings changed")
        require(len(decoded["removed"]) == 12, "removal count changed")
        require(all(item["kind"] == "state" for item in decoded["removed"]),
                "a non-state item was removed")
        require([item["source_index"] for item in decoded["removed"]] ==
                [item[0] for item in generator.REMOVALS],
                "removal order changed")
        require(all(item["proof"]["gap"][0] > 0 and item["proof"]["gap"][1] > 0
                    for item in decoded["removed"]), "proof gap is not positive")
        proof_records = [
            {
                "derived_index": item["source_index"],
                "state_id": item["state_id"],
                **item["proof"],
            }
            for item in decoded["removed"]
        ]
        require(generator.canonical_digest(proof_records) ==
                generator.CERTIFICATE["proof_sha256"],
                "embedded exact proof digest changed")
        require(decoded["derived_frontier"]["work_items"] == 177,
                "remaining count changed")
        remaining_kinds = {}
        for item in decoded["derived_frontier"]["items"]:
            remaining_kinds[item["kind"]] = remaining_kinds.get(item["kind"], 0) + 1
        require(remaining_kinds == generator.EXPECTED_REMAINING_KINDS,
                "remaining kind census changed")
        require(decoded["digest"] == generator.canonical_digest({
            key: value for key, value in decoded.items() if key != "digest"
        }), "artefact digest is invalid")

        source = generator.load_source()
        removed = {item[0] for item in generator.REMOVALS}
        expected_remaining = [
            item for index, item in enumerate(source["derived_frontier"]["items"])
            if index not in removed
        ]
        require(decoded["derived_frontier"]["items"] == expected_remaining,
                "ordered 177-item remainder changed")

        second = root / "derived-177-second.json"
        second_artefact, second_sha256 = generator.generate(second, fake_certificate)
        require(second_artefact == artefact, "repeated artefact differs")
        require(second.read_bytes() == output.read_bytes(),
                "repeated canonical bytes differ")
        require(second_sha256 == output_sha256, "repeated output hash differs")

        # Exercise the real certificate in a temporary destination and bind
        # the exact bytes expected from the frozen generator.
        real_output = root / "derived-177-real-certificate.json"
        real_artefact, real_sha256 = generator.generate(real_output)
        require(real_sha256 == EXPECTED_REAL_FILE_SHA256,
                "real-certificate output hash changed")
        require(real_artefact["digest"] == EXPECTED_REAL_DIGEST,
                "real-certificate canonical digest changed")
        require(sha256(real_output.read_bytes()).hexdigest() ==
                EXPECTED_REAL_FILE_SHA256,
                "real-certificate file bytes changed")

        collision = root / "collision.json"
        collision.write_text("user data", encoding="ascii")
        expect_error(
            lambda: generator.write_new_immutable(
                collision, {"x": 1}, audit.BRANCH_ROOT),
            "refusing to overwrite",
        )
        require(collision.read_text(encoding="ascii") == "user data",
                "collision target changed")

        failed = root / "failed.json"
        original_link = generator.os.link
        def injected_link_failure(*_arguments, **_keywords):
            raise OSError("injected pre-link failure")
        generator.os.link = injected_link_failure
        try:
            try:
                generator.write_new_immutable(
                    failed, {"x": 1}, audit.BRANCH_ROOT)
            except OSError as error:
                require("injected pre-link failure" in str(error),
                        "wrong injected failure")
            else:
                raise AssertionError("injected link failure was not raised")
        finally:
            generator.os.link = original_link
        require(not failed.exists(), "failure injection created a target")
        require(not tuple(root.glob(".failed.json.*.staged")),
                "failure injection left a staged file")

        inside_bundle = audit.BRANCH_ROOT / "forbidden-derived-177.json"
        expect_error(
            lambda: generator.write_new_immutable(
                inside_bundle, {"x": 1}, audit.BRANCH_ROOT),
            "outside the published branch",
        )
        require(not inside_bundle.exists(), "branch-local output was created")

        alias = root / "directory-alias"
        alias.symlink_to(generator.DIRECTORY, target_is_directory=True)
        aliased_inside = (
            alias / "checkpoints" / "a55-independent-v3-branch-20261206-01" /
            "forbidden-aliased-derived-177.json"
        )
        expect_error(
            lambda: generator.write_new_immutable(
                aliased_inside, {"x": 1}, audit.BRANCH_ROOT),
            "outside the published branch",
        )
        require(not (audit.BRANCH_ROOT / aliased_inside.name).exists(),
                "symlink-aliased branch output was created")

    probe = run(
        [sys.executable, "-O", str(GENERATOR_PATH), "--help"],
        stdout=PIPE, stderr=PIPE, text=True, timeout=5, check=False,
    )
    require(probe.returncode != 0, "optimised generator unexpectedly ran")
    require("refuses optimised Python" in probe.stderr,
            "generator optimisation refusal marker missing")
    self_probe = run(
        [sys.executable, "-O", str(Path(__file__).resolve())],
        stdout=PIPE, stderr=PIPE, text=True, timeout=5, check=False,
    )
    require(self_probe.returncode != 0, "optimised self-test unexpectedly ran")
    require("refuses optimised Python" in self_probe.stderr,
            "self-test optimisation refusal marker missing")
    require(generator.SOURCE_PATH.read_bytes() == source_before,
            "self-test changed the 189-item source artefact")
    require(audit.snapshot_bundle(audit.BRANCH_ROOT) == branch_before,
            "self-test changed the published branch bundle")
    print(
        "a55 certified derived 177 frontier self-test: PASS "
        "(temporary outputs only; ordered 189 - 12 = 177)"
    )


if __name__ == "__main__":
    main()
