#!/usr/bin/env python3
"""Replay the exact path to the timed denominator without factoring it."""

import contextlib
from importlib.util import module_from_spec, spec_from_file_location
import io
from pathlib import Path
import signal


DIRECTORY = Path(__file__).resolve().parent
CHECKPOINT = DIRECTORY / "checkpoints" / "a55-simple5-frontier.json"
MANAGER_PATH = DIRECTORY / "erdos1052-a55-checkpointed-support-search.py"
CERTIFICATE_PATH = DIRECTORY / "erdos1052-a55-simple5-timeout-support-exclusion.py"
PENDING_STATE_ID = "36fcd68303fceace6d36850d908a6df96e98fb3e88630b42da5dc563ca204074"


def load_module(name, path):
    specification = spec_from_file_location(name, path)
    if specification is None or specification.loader is None:
        raise RuntimeError(f"cannot load {path}")
    module = module_from_spec(specification)
    specification.loader.exec_module(module)
    return module


manager = load_module("erdos1052_checkpoint_manager", MANAGER_PATH)
certificate = load_module("erdos1052_timeout_certificate", CERTIFICATE_PATH)


class FoundTarget(Exception):
    pass


class ProvenancePruner(manager.support.SupportPruner):
    def __init__(self):
        super().__init__(verbose=False)
        self.found = False

    def __call__(self, denominator, budget, accepted_rows):
        if denominator == certificate.RESIDUAL_DENOMINATOR:
            if budget != 17:
                raise ArithmeticError(f"target budget changed: {budget}")
            if tuple(accepted_rows) != certificate.PREFIX:
                raise ArithmeticError("target prefix changed")
            self.found = True
            raise FoundTarget
        return super().__call__(denominator, budget, accepted_rows)


def main():
    checkpoint = manager.load_checkpoint(CHECKPOINT)
    if not checkpoint["pending"] or checkpoint["pending"][0]["id"] != PENDING_STATE_ID:
        raise ArithmeticError("durable first pending state changed")
    initial = manager.decode_state(checkpoint["pending"][0])

    # This guard makes it impossible for the provenance run to repeat the
    # expensive factorisation even if the callback order changes.
    certified_factors = manager.ENUMERATE.__globals__["certified_factors"]

    def refuse_target(value):
        if value == certificate.RESIDUAL_DENOMINATOR:
            raise ArithmeticError("attempted to factor intercepted denominator")
        return certified_factors(value)

    manager.ENUMERATE.__globals__["certified_factors"] = refuse_target
    pruner = ProvenancePruner()

    def timeout(_signal, _frame):
        manager.terminate_pari()
        raise TimeoutError("provenance replay exceeded 45 seconds")

    signal.signal(signal.SIGALRM, timeout)
    signal.alarm(45)
    captured = io.StringIO()
    try:
        with contextlib.redirect_stdout(captured):
            manager.ENUMERATE(
                55,
                **manager.case_arguments("simple5"),
                denominator_prune=pruner,
                initial_states=[initial],
            )
    except FoundTarget:
        pass
    else:
        raise ArithmeticError("enumerator did not reach the intercepted denominator")
    finally:
        signal.alarm(0)
        manager.ENUMERATE.__globals__["certified_factors"] = certified_factors
        manager.support.PARI.close()

    if not pruner.found:
        raise ArithmeticError("target callback was not certified")
    print("timed-denominator provenance replay passed before target factorisation")


if __name__ == "__main__":
    main()
