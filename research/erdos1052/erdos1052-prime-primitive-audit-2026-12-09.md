# Prime / primitive family audit (2026-12-09)

Scope: the 16 `erdos1052-primitive-*`, `prime-exponent`, `prime-index`,
`prime-tail`, `prime-product` files.

## Executable evidence

| script | result |
|---|---|
| `prime-product-gap-replay.py` | PASS earlier in the session: 16,632 finite prime products and 4,360 finite integer products verified |
| `primitive-low-cost-obstruction.py` | exit 0; `cost=12: q=20479, p=42777736049` |
| `primitive-order-saturation-prune.py` | exit 0; "primitive-order saturation module self-test: ok" |
| `primitive-order-saturation-prune-a55-replay.py` | exit 0; "standalone saturation module a55 replay: PASS" |

## Verdict

Every executable artifact in the family passes; no mismatch found.  The
prose arguments were not re-proved.

## Desk

The H4 lease was refused again (eighteenth attempt, `404 not_found_or_solved`).
