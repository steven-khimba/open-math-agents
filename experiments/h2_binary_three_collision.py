"""Replay the fixed 3-chains used to exclude the two z=1201 H2 pairs.

The general binary-three collision is proved in the accompanying research
note.  This replay checks the two numerical instantiations, including a
rigorous PARI/GP primality proof for the 99-digit prime in the e=32 chain.
"""

from __future__ import annotations

import json
import math
import re
import subprocess


Z = 1201
P32 = int(
    "175527934042117994664658483884920430661867801034162386865636772884"
    "131428018830469370115773797139201"
)
Q32 = int(
    "237199910867727019817106059303946527921442974370489711980590233627"
    "2046324578790126623186132393773"
)
Q47 = int(
    "455634793185430552851315364572260780872144127109932537758963833491"
    "875664036353992396170346246451225060917175745226372484780307295924"
    "3065787601"
)


def small_prime(n: int) -> bool:
    if n < 2:
        return False
    for divisor in range(2, math.isqrt(n) + 1):
        if n % divisor == 0:
            return False
    return True


def pari_proves_prime(n: int, timeout: int = 60) -> bool:
    result = subprocess.run(
        ["gp", "-q"],
        input=f"print(isprime({n}))\nquit\n",
        capture_output=True,
        text=True,
        timeout=timeout,
        check=True,
    )
    lines = [line.strip() for line in result.stdout.splitlines() if line.strip()]
    return bool(lines and re.fullmatch(r"1", lines[-1]))


def replay() -> dict[str, object]:
    assert Z % 3 == 1

    assert Z**32 + 1 == 2 * P32
    assert pari_proves_prime(P32)
    assert P32 + 1 == 2 * 37 * Q32
    assert all(small_prime(p) for p in (37, 19, 5, 3))
    assert 37 + 1 == 2 * 19
    assert 19 + 1 == 4 * 5
    assert 5 + 1 == 2 * 3

    assert Z**47 + 1 == 2 * 601 * Q47
    assert all(small_prime(p) for p in (601, 7, 43, 11, 3))
    assert 601 + 1 == 2 * 7 * 43
    assert 43 + 1 == 4 * 11
    assert 11 + 1 == 4 * 3

    return {
        "schema_version": 1,
        "z": Z,
        "z_mod_3": Z % 3,
        "pairs": [
            {
                "e": 32,
                "status": "EXCLUDED_BY_BINARY_THREE_COLLISION",
                "initial_proved_prime": str(P32),
                "forced_chain_to_3": [str(P32), 37, 19, 5, 3],
            },
            {
                "e": 47,
                "status": "EXCLUDED_BY_BINARY_THREE_COLLISION",
                "initial_proved_prime": "601",
                "forced_chain_to_3": [601, 43, 11, 3],
                "additional_forced_prime": 7,
            },
        ],
    }


if __name__ == "__main__":
    print(json.dumps(replay(), indent=2, sort_keys=True))
