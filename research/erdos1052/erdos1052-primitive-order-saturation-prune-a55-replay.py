#!/usr/bin/env python3
"""Apply the standalone saturation module to the three audited a=55 states."""

from hashlib import sha256
from os import killpg
from pathlib import Path
from runpy import run_path
from signal import SIGKILL
from subprocess import PIPE, Popen, TimeoutExpired
from sys import executable


DIRECTORY = Path(__file__).resolve().parent
MODULE_PATH = DIRECTORY / "erdos1052-primitive-order-saturation-prune.py"
MODULE_SHA256 = "88da5f811aa41ab2f1eaba33211890b70396e2b5cc0788d12e5b19e25fefead4"
CERTIFICATES = (
    (
        "erdos1052-a55-simple5-cached-timeout2-successor-exclusion.py",
        "b39ab6aa92fb2a714b425b1be57164a5897b63b6749b403bc89b7271710ff327",
        331, 48,
    ),
    (
        "erdos1052-a55-simple5-cached-timeout3-successor-exclusion.py",
        "58d9e012f58c90117ab13946c067cd3db6d1233ac9a722543e14c97216e32f60",
        11, 116,
    ),
    (
        "erdos1052-a55-simple5-cached-timeout4-successor-exclusion.py",
        "a25675266a73d6983d6738308ff188304e609852e5f5a7d25c5dd3e064ac1056",
        11, 116,
    ),
)
CERTIFICATE_TIMEOUT_SECONDS = 30


def bounded_certificate_replay(path):
    process = Popen(
        [executable, str(path)], stdout=PIPE, stderr=PIPE, text=True,
        start_new_session=True,
    )
    try:
        stdout, stderr = process.communicate(timeout=CERTIFICATE_TIMEOUT_SECONDS)
    except TimeoutExpired as error:
        killpg(process.pid, SIGKILL)
        process.communicate()
        raise TimeoutError(f"certificate timed out: {path.name}") from error
    assert process.returncode == 0, (path.name, stdout, stderr)
    assert not stderr.strip(), (path.name, stderr)


def main():
    assert sha256(MODULE_PATH.read_bytes()).hexdigest() == MODULE_SHA256
    module = run_path(str(MODULE_PATH))
    decisions = []
    for filename, expected_hash, base, exponent in CERTIFICATES:
        path = DIRECTORY / filename
        assert sha256(path.read_bytes()).hexdigest() == expected_hash
        bounded_certificate_replay(path)
        certificate = run_path(str(path))
        decision = module["decide"](
            residual_numerator=certificate["RESIDUAL_NUMERATOR"],
            residual_denominator=certificate["RESIDUAL_DENOMINATOR"],
            support_factors=certificate["SUPPORT_FACTORS"],
            prefix_bases=certificate["PREFIX"],
            budget=18,
            candidate_base=base,
            candidate_exponent=exponent,
        )
        module["verify_decision"](decision)
        assert decision["applies"] and decision["pruned"]
        assert decision["reason"] == "primitive_order_recipient_unavailable"
        decisions.append(decision["digest"])
    assert len(set(decisions)) == 3
    print("standalone saturation module a55 replay: PASS")


if __name__ == "__main__":
    main()
