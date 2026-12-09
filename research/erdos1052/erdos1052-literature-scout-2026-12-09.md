# Literature scout for Erdős 1052 (2026-12-09)

Compiled from erdosproblems.com/1052, OEIS A002827, the LTS wiki, the local
notes, the Fibonacci Quarterly archives, zbMATH and the arXiv.
`n = 2^a m` (m odd), `a = v2(n)`, `b = omega(m)`.

## Theorems the project already knows

| Authors | Statement | Source |
|---|---|---|
| Subbarao-Warren 1966 | no odd UPN; `a <= 2` gives 6, 60, 90 | CMB 1966 |
| Subbarao et al. 1972 | `a <= 10` gives 6, 60, 90, 87360; `b = 6` impossible; new UPN has `a >= 11`, `b >= 7` | ualberta PDF |
| Wall 1975 | fifth UPN `2^18 * ... * 313` | CMB 1975 |
| Wall 1988 | no UPN with exactly 7 or 8 odd components; a new one has `b >= 9` | Fib. Quart. 26 |
| Graham 1989 | squarefree odd part gives 6, 60, 87360 | Fib. Quart. 27 |
| Goto 2007 | UPN with `k` distinct primes satisfies `N < 2^(2^k)` | Rocky Mountain J. |
| Frey 1978 | `3 ∤ n` forces `144 | a`, `n > 10^440` | Elem. Math. 1978 |
| Maciejewski 2026 | `a <= 17` or `a in {19,21,23,25}` gives the known list | arXiv:2605.20475 |

## Genuinely missing from the project (found by this scout)

| Authors | Statement | How it could help |
|---|---|---|
| **Wall 1987** | any new UPN has an odd component `> 2^15` | support restriction (not in notes or wiki) |
| **DeBoer 1993** | 90 is the only UPN of the form `2^m * 3^2 * s`, `s` squarefree, coprime to 6 | exactly a subcase of open target `R49.H2` (one repeated odd prime) |
| Hagis 1984 | bounds for unitary multiperfect `sigma*(n) = k n`, `k > 2` | only if the project generalises beyond `k = 2` |
| Sitaramaiah-Subbarao 1998 | `p^a | sigma*(n)`, `n | sigma*(p^a)` => `m = p^a n` satisfies `m | sigma*(m)`; 3 solutions (6, 90) | structural supplier lemma |
| Shen-Zhao 2025 | low-`omega` classification for generalised unitary multiperfects | different equation (`k = 2` variant) |

## Relations between `a` and `b` from the table

- `b <= a + 1` (product formula; project lemma).
- `a < 2^b` (Goto: `2^{2a} < n < 2^{2^{b+1}}`).  Together with `b <= a+1`
  this brackets `(a, b)` in `log2(a) <= b <= a+1` -- no contradiction.
- `b >= 9` for new UPN (Wall 1988); `a >= 11` (Subbarao et al.).
- `3 ∤ n` => `b > 144` and `a >= 144` (Frey; the project's formalisation
  currently reaches `a >= 50`).

Spot-checked here with exact arithmetic: all five known UPN satisfy
`a < 2^b` and `n < 2^(2^(b+1))`; 90 is the only known one of the DeBoer
form (`2 * 3^2 * 5`); the known five all have every component below
`2^15` (= 32768), consistent with Wall 1987 applying only to new ones.

## Verdict

No located theorem bounds `a` (or `b`) from above: the literature gives
only lower bounds and structural restrictions.  The open leaf is not
addressed by existing results.  The two most actionable items for this
project are Wall 1987 and DeBoer 1993 (the latter is a proved subcase of
`R49.H2`).
