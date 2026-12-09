# Terminal-prime-bounds audit (2026-12-09)

Scope: `erdos1052-terminal-prime-bounds.md`.  Method: re-derive every
concrete arithmetic claim exactly, run the linked certificate programs.

## Results

- **No Python blocks** in the note itself; the four linked certificate
  programs were run and reproduce their quoted values verbatim:
  - `erdos1052-two-terminal-cutoff.py`: 540 unjoined / 145 joined;
    upper endpoint `64042881638416128/32023712158203125 < 1.99986`;
  - `erdos1052-pure-forest-gap.py`: 374 states, 7 initial forests,
    largest horizon 5,960,169,532,829;
  - `erdos1052-stripped-minimum31.py`: 1,299 states at horizon 3,004;
    130 at horizon 1,532;
  - `erdos1052-stripped-tail.py`: 46,318 / 79,005 / 58,220 / 51,675.
- **Every re-derivable arithmetic claim OK, no mismatch**: the `61/50` and
  `32/17` comparisons, `2048/1025` thresholds, `729/512` branch bounds,
  `3801/3125`, `100063/100000`, `250021/250000`, the `1/200000000000`
  repeated-prime bound via `B(K)`, the chain telescopes
  `prod (1+1/q_j) <= (q+1)/(q-1)`, the `H`-function derivative identity and
  monotonicity, the pair/row enumerations (including the 24-entry row), the
  `3^11`-branch bookkeeping `2^18/(3^6 * 257)`, the `5^4` core arithmetic,
  and `sigma*(n) = 2n` for all five known numbers.
- Claims not independently confirmable here rest on unexecuted certificate
  classifications (the `a <= 3` Lean classification, the 134 small sole
  cores, the `5^4` classification); the surrounding constants are
  consistent, e.g. `134 = 45*3 - 1` and `120+2+12 = 134`.

## Verdict

The note's arithmetic is sound on the evidence available; no mismatch and
no failed certificate.
