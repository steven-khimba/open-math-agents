#!/usr/bin/env python3
"""Temporary-output tests for the certified 167-item a=55 frontier generator."""

from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
from subprocess import PIPE, run
import sys
import tempfile


if sys.flags.optimize != 0:
    raise RuntimeError("certified derived 167 self-test refuses optimised Python")


DIRECTORY = Path(__file__).resolve().parent
GENERATOR_PATH = DIRECTORY / "erdos1052-a55-certified-derived-167-frontier.py"
GENERATOR_SHA256 = "15308ec9149eb29366545e8f1f8a691cf9430bb99d799b05eeebcf9c8e52534f"
EXPECTED_REAL_FILE_SHA256 = (
    "a4127455877fe1f9f6caec71606998ea5419374363edb91cfeded4147c84d8f3"
)
EXPECTED_REAL_DIGEST = "9793c7e5e0b4597321558e259a457459feec4612a399ab550403939156d6a65b"
EXPECTED_WORK_SHA256 = "a26087248c51af120342be33c4274d293b9dc19ab29b49c95207c21f8c441627"


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def load_generator():
    require(sha256(GENERATOR_PATH.read_bytes()).hexdigest() == GENERATOR_SHA256,
            "pinned generator changed")
    specification = spec_from_file_location("a55_167_generator_tested", GENERATOR_PATH)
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
        "source_177_indices": specification["source_177_indices"],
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
    with tempfile.TemporaryDirectory(prefix="a55-derived-167-test-") as name:
        root = Path(name)
        fake_output = root / "derived-167-fake.json"
        fake_artefact, fake_sha256 = generator.generate(
            fake_output, fake_certificate)
        require(fake_output.exists() and not fake_output.is_symlink(),
                "fake output was not created")
        require(fake_output.stat().st_mode & 0o222 == 0,
                "fake output is writable")
        require(sha256(fake_output.read_bytes()).hexdigest() == fake_sha256,
                "fake output hash differs")
        decoded = json.loads(fake_output.read_text(encoding="ascii"))
        require(decoded == fake_artefact, "canonical fake output differs")
        require(decoded["schema"] ==
                "erdos1052-a55-certified-derived-frontier-167-v1",
                "schema changed")
        require(decoded["status"] == "non_executable_research_artefact" and
                decoded["scope"]["execution_prohibited"] is True,
                "non-executable scope changed")
        require(decoded["source"]["work_items"] == 171 and
                decoded["source"]["work_sha256"] == generator.SOURCE_WORK_SHA256,
                "source binding changed")
        require([
            (record["source_177_index"], record["source_171_index"])
            for record in decoded["removed"]
        ] == [(165, 163), (166, 164), (171, 168), (172, 169)],
            "identity-to-order mapping changed")
        require(len({record["state_id"] for record in decoded["removed"]}) == 4,
                "removed state IDs are not unique")
        require(decoded["derived_frontier"]["work_items"] == 167 and
                decoded["derived_frontier"]["work_sha256"] ==
                EXPECTED_WORK_SHA256, "167-item frontier binding changed")
        require(decoded["digest"] == generator.canonical_digest({
            key: value for key, value in decoded.items() if key != "digest"
        }), "fake artefact digest is invalid")

        source = generator.load_source()
        identified = generator.identify_removals(source)
        removed_171 = {record["source_171_index"] for record in identified}
        expected = [
            item for index, item in
            enumerate(source["derived_frontier"]["items"])
            if index not in removed_171
        ]
        require(decoded["derived_frontier"]["items"] == expected,
                "ordered 167-item remainder changed")

        repeat = root / "derived-167-fake-repeat.json"
        repeated, repeated_sha = generator.generate(repeat, fake_certificate)
        require(repeated == fake_artefact and repeated_sha == fake_sha256 and
                repeat.read_bytes() == fake_output.read_bytes(),
                "repeated fake generation differs")

        real_output = root / "derived-167-real.json"
        real_artefact, real_sha256 = generator.generate(real_output)
        require(real_sha256 == EXPECTED_REAL_FILE_SHA256,
                "real output file hash changed")
        require(real_artefact["digest"] == EXPECTED_REAL_DIGEST and
                real_artefact["derived_frontier"]["work_sha256"] ==
                EXPECTED_WORK_SHA256, "real output binding changed")

        collision = root / "collision.json"
        collision.write_text("user data", encoding="ascii")
        expect_error(
            lambda: generator.write_new_immutable(collision, {"x": 1}),
            "refusing to overwrite",
        )
        require(collision.read_text(encoding="ascii") == "user data",
                "collision target changed")

        failed = root / "failed.json"
        original_link = generator.os.link
        def injected_link_failure(*_arguments, **_keywords):
            raise OSError("injected link failure")
        generator.os.link = injected_link_failure
        try:
            try:
                generator.write_new_immutable(failed, {"x": 1})
            except OSError as error:
                require("injected link failure" in str(error),
                        "wrong injected failure")
            else:
                raise AssertionError("injected link failure was not raised")
        finally:
            generator.os.link = original_link
        require(not failed.exists() and
                not tuple(root.glob(".failed.json.*.staged")),
                "failure injection left output")

        alias = root / "parent-alias"
        alias.symlink_to(root, target_is_directory=True)
        expect_error(
            lambda: generator.write_new_immutable(alias / "aliased.json", {"x": 1}),
            "output parent is absent or symlinked",
        )

    probe = run(
        [sys.executable, "-O", str(GENERATOR_PATH), "--help"],
        stdout=PIPE, stderr=PIPE, text=True, timeout=5, check=False,
    )
    require(probe.returncode != 0 and "refuses optimised Python" in probe.stderr,
            "generator optimisation refusal changed")
    self_probe = run(
        [sys.executable, "-O", str(Path(__file__).resolve())],
        stdout=PIPE, stderr=PIPE, text=True, timeout=5, check=False,
    )
    require(self_probe.returncode != 0 and
            "refuses optimised Python" in self_probe.stderr,
            "self-test optimisation refusal changed")
    require(generator.SOURCE_PATH.read_bytes() == source_before,
            "self-test changed the 171-item source")
    print(
        "a55 certified derived 167 frontier self-test: PASS "
        "(temporary outputs only; ordered 171 - 4 = 167)"
    )


if __name__ == "__main__":
    main()
