#!/usr/bin/env python3
"""Temporary-output tests for the certified a=55 derived-frontier generator."""

from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
from subprocess import PIPE, run
import sys
import tempfile


if sys.flags.optimize != 0:
    raise RuntimeError("certified derived frontier self-test refuses optimised Python")


DIRECTORY = Path(__file__).resolve().parent
GENERATOR_PATH = DIRECTORY / "erdos1052-a55-certified-derived-frontier.py"


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def load_generator():
    specification = spec_from_file_location("a55_certified_frontier_tested", GENERATOR_PATH)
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
    before = generator.load_audit().snapshot_bundle(generator.BRANCH_ROOT)
    with tempfile.TemporaryDirectory(prefix="a55-derived-frontier-test-") as name:
        root = Path(name)
        output = root / "derived.json"
        artefact, output_sha256 = generator.generate(output, fake_certificate)
        require(output.exists() and not output.is_symlink(), "output was not created")
        require(output.stat().st_mode & 0o222 == 0, "output is writable")
        require(sha256(output.read_bytes()).hexdigest() == output_sha256,
                "reported output hash differs")
        decoded = json.loads(output.read_text(encoding="ascii"))
        require(decoded == artefact, "canonical output does not decode to artefact")
        require(decoded["status"] == "non_executable_research_artefact",
                "scope label changed")
        require(decoded["source"]["work_items"] == 193, "source count changed")
        require(len(decoded["removed"]) == 4, "removal count changed")
        require(decoded["derived_frontier"]["work_items"] == 189,
                "remaining count changed")
        require(decoded["digest"] == generator.canonical_digest({
            key: value for key, value in decoded.items() if key != "digest"
        }), "artefact digest is invalid")

        second_output = root / "derived-second.json"
        second_artefact, second_sha256 = generator.generate(
            second_output, fake_certificate
        )
        require(second_artefact == artefact, "repeated artefact differs")
        require(second_output.read_bytes() == output.read_bytes(),
                "repeated canonical bytes differ")
        require(second_sha256 == output_sha256, "repeated output hash differs")

        collision = root / "collision.json"
        collision.write_text("user data", encoding="ascii")
        expect_error(lambda: generator.write_new_immutable(collision, {"x": 1}),
                     "refusing to overwrite")
        require(collision.read_text(encoding="ascii") == "user data",
                "collision target was changed")

        failed = root / "failed.json"
        original_link = generator.os.link
        def injected_link_failure(*_arguments, **_keywords):
            raise OSError("injected pre-link failure")
        generator.os.link = injected_link_failure
        try:
            try:
                generator.write_new_immutable(failed, {"x": 1})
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

        inside_bundle = generator.BRANCH_ROOT / "forbidden-derived.json"
        expect_error(lambda: generator.write_new_immutable(inside_bundle, {"x": 1}),
                     "outside the published branch")
        require(not inside_bundle.exists(), "branch-local output was created")

        alias = root / "directory-alias"
        alias.symlink_to(generator.DIRECTORY, target_is_directory=True)
        aliased_inside = (
            alias / "checkpoints" / "a55-independent-v3-branch-20261206-01" /
            "forbidden-aliased-derived.json"
        )
        expect_error(lambda: generator.write_new_immutable(aliased_inside, {"x": 1}),
                     "outside the published branch")
        require(not (generator.BRANCH_ROOT / aliased_inside.name).exists(),
                "symlink-aliased branch output was created")

    probe = run(
        [sys.executable, "-O", str(GENERATOR_PATH), "--help"],
        stdout=PIPE, stderr=PIPE, text=True, check=False,
    )
    require(probe.returncode != 0, "optimised generator unexpectedly ran")
    require("refuses optimised Python" in probe.stderr,
            "optimisation refusal marker missing")
    require(generator.load_audit().snapshot_bundle(generator.BRANCH_ROOT) == before,
            "self-test changed the published branch bundle")
    print("a55 certified derived frontier self-test: PASS (temporary output only)")


if __name__ == "__main__":
    main()
