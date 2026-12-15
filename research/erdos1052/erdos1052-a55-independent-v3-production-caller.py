#!/usr/bin/env python3
"""Fail-closed gate for the not-yet-qualified production continuation caller.

This module intentionally exposes no provisioning or batch capability.  It
pins the independently audited components and makes the remaining external
supervision and authority requirements machine-readable.
"""

from argparse import ArgumentParser
from hashlib import sha256
import json
from pathlib import Path

DIRECTORY = Path(__file__).resolve().parent
WRAPPER_PATH = DIRECTORY / "erdos1052-a55-independent-v3-production-wrapper.py"
WRAPPER_SHA256 = "8f9dbec54bfec371bc2072dc7366a52ae1f3cba8bac4bd1ff8686e40ffafae41"
RUNNER_PATH = DIRECTORY / "erdos1052-a55-independent-v3-suffix-runner.py"
RUNNER_SHA256 = "46ec6380b41d68af986a92a83f136c0d419aff2f27bc1298791db9a5e7456da7"
BUNDLE_PATH = (DIRECTORY / "checkpoints" /
               "a55-independent-v3-branch-20261206-01")
EXPECTED_HEAD_RAW_SHA256 = (
    "2254a57689334562d8ca9c56111f6ad8087fe5a2c3b82a2934ed9de69fb948ef")
SCHEMA = "erdos1052-a55-independent-v3-production-caller-gate-v1"

BLOCKERS = (
    "a local supervisor and stopped launch shim must record the wrapper child "
    "PGID before releasing that child to execute",
    "restart recovery must reap a recorded leader-gone process group before "
    "clearing the local running journal",
    "the published bundle, legacy source, continuation and retained journal "
    "must be mutually non-nested to contain accidental writes",
    "two-pass calibration must time the exact post-provision child preamble: "
    "both registry proofs, prefix validation, runner validation, combined "
    "semantic replay and suffix-authority verification",
    "the exact one-batch request and prior control digest must be atomically "
    "fsynced to the local journal before spawn; uncertain recovery may resume "
    "only that transition",
    "complete status must still revalidate prefix, suffix authority, current "
    "control and full combined replay before reporting success",
    "the caller must record that coordinated local rollback is not detected and "
    "can only cause deterministic work to be repeated",
    "the new caller, supervisor, provisioning and recovery fixtures require an "
    "independent final-hash audit before any real runner is provisioned",
)


class CallerBlocked(RuntimeError):
    pass


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def status():
    observed = {
        "wrapper_sha256": file_sha(WRAPPER_PATH),
        "runner_sha256": file_sha(RUNNER_PATH),
        "expected_head_raw_sha256": file_sha(BUNDLE_PATH / "expected-head.json"),
    }
    pins_match = observed == {
        "wrapper_sha256": WRAPPER_SHA256,
        "runner_sha256": RUNNER_SHA256,
        "expected_head_raw_sha256": EXPECTED_HEAD_RAW_SHA256,
    }
    return {
        "schema": SCHEMA,
        "audited_component_pins_match": pins_match,
        "production_caller_qualified": False,
        "provisioning_enabled": False,
        "batch_enabled": False,
        "published_bundle": str(BUNDLE_PATH.resolve()),
        "observed": observed,
        "blockers": list(BLOCKERS),
        "scope": "read-only-gate-no-runner-no-batch",
    }


def refuse(action):
    report = status()
    if not report["audited_component_pins_match"]:
        raise CallerBlocked("audited component pin mismatch")
    raise CallerBlocked(
        f"{action} is disabled: local supervision and journal prerequisites "
        "are not qualified")


def selftest():
    report = status()
    assert report["audited_component_pins_match"]
    assert not report["production_caller_qualified"]
    assert not report["provisioning_enabled"] and not report["batch_enabled"]
    for action in ("provision", "run-once"):
        try:
            refuse(action)
        except CallerBlocked as error:
            assert "disabled" in str(error)
        else:
            raise AssertionError(f"{action} did not fail closed")
    print("independent v3 production caller gate self-test: ok")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("status", "selftest", "provision",
                                           "run-once"))
    arguments = parser.parse_args()
    if arguments.action == "status":
        print(json.dumps(status(), sort_keys=True, indent=2))
    elif arguments.action == "selftest":
        selftest()
    else:
        refuse(arguments.action)


if __name__ == "__main__":
    main()
