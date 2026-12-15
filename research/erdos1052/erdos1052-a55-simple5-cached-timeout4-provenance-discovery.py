#!/usr/bin/env python3
"""Read-only bounded interception of the fourth cached-search target state."""

import contextlib
from fractions import Fraction
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import io
from pathlib import Path
import signal


DIRECTORY = Path(__file__).resolve().parent
DRIVER_PATH = DIRECTORY / "erdos1052-a55-cached-multi-prune-v2-driver.py"
OUTER_PATH = (
    DIRECTORY / "checkpoints" / "a55-simple5-cached-multi-prune-v2-run.json"
)
EXPECTED_FIRST_STATE = (
    "a05c3e26ca04e5c86fc8429e16d95753438c0785a3526174fc759c41183d8ba4"
)
TARGET = int(
    "160292576994935988377081358820962229986282683974126188659733067062916166"
    "076820726816445770176523699871202253240542024767492091501229587950405533"
    "920908376056059338040326816535951901782418009190066861069216696623445445"
    "0104650479696490712211665682827970314197232878361"
)


def load_module(name, path):
    specification = spec_from_file_location(name, path)
    if specification is None or specification.loader is None:
        raise RuntimeError(f"cannot load {path}")
    module = module_from_spec(specification)
    specification.loader.exec_module(module)
    return module


class FoundTarget(Exception):
    pass


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def main():
    driver = load_module("erdos1052_multi_v2_timeout4_discovery", DRIVER_PATH)
    outer, inner, checkpoint, cache = driver.runtime.load_bound_run(OUTER_PATH)
    manager = driver.manager
    inner_path = Path(outer["inner_descriptor_path"])
    checkpoint_path = Path(inner["checkpoint_path"])
    cache_path = Path(inner["cache_path"])
    protected = (OUTER_PATH, inner_path, checkpoint_path, cache_path)
    before = {path: file_sha(path) for path in protected}

    if not checkpoint["pending"] or checkpoint["pending"][0]["id"] != EXPECTED_FIRST_STATE:
        raise ArithmeticError("cached frontier first pending state changed")
    initial = manager.decode_state(checkpoint["pending"][0])

    def refuse_cache_write(*_arguments, **_keywords):
        raise ArithmeticError("read-only provenance encountered a cache miss")

    cache._merge = refuse_cache_write
    previous_pruner = driver.MultiPruner(verbose=False)
    found = {}

    class Interceptor:
        prunes = 0

        def __call__(self, denominator, budget, accepted_rows):
            if denominator == TARGET:
                found["budget"] = budget
                found["rows"] = tuple(accepted_rows)
                raise FoundTarget
            result = previous_pruner(denominator, budget, accepted_rows)
            self.prunes = previous_pruner.prunes
            return result

    current_factors = manager.ENUMERATE.__globals__["certified_factors"]

    def refuse_target_factor(value):
        if value == TARGET:
            raise ArithmeticError("attempted to factor intercepted fourth target")
        return current_factors(value)

    manager.ENUMERATE.__globals__["certified_factors"] = refuse_target_factor
    manager.support.MODULE["certified_factors"] = refuse_target_factor
    driver.base.GENERIC_GLOBALS["certified_factors"] = refuse_target_factor

    def timeout(_signal, _frame):
        manager.terminate_pari()
        raise TimeoutError("fourth-target provenance exceeded 60 seconds")

    manager.install_memory_guard(512)
    signal.signal(signal.SIGALRM, timeout)
    signal.alarm(60)
    captured = io.StringIO()
    try:
        with contextlib.redirect_stdout(captured):
            manager.ENUMERATE(
                55,
                **manager.case_arguments("simple5"),
                denominator_prune=Interceptor(),
                initial_states=[initial],
            )
    except FoundTarget:
        pass
    else:
        raise ArithmeticError("enumerator did not reach the fourth target")
    finally:
        signal.alarm(0)
        manager.terminate_pari()
        manager.support.PARI.close()

    after = {path: file_sha(path) for path in protected}
    if before != after:
        raise ArithmeticError("read-only provenance changed a bound artifact")
    rows = found["rows"]
    residual = Fraction(2 * 2**55, 2**55 + 1)
    for row in rows:
        residual /= driver.cert3.ABUNDANCE(row)
    if residual.denominator != TARGET:
        raise ArithmeticError("intercepted rows do not recompose target denominator")
    print(f"state_id={EXPECTED_FIRST_STATE}")
    print(f"budget={found['budget']}")
    print(f"rows={rows!r}")
    print(f"residual_numerator={residual.numerator}")
    print(f"residual_denominator={residual.denominator}")
    print(f"checkpoint_sha256={before[checkpoint_path]}")
    print(f"cache_sha256={before[cache_path]}")
    print("fourth target provenance replay matched before factorisation")


if __name__ == "__main__":
    main()
