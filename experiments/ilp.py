"""Exact binary ILP for unitary perfect numbers with bounded components.

Fix a = v_2(n) and a bound B on the odd prime-power components p^e.

Comparing p-adic valuations in

    (2^a + 1) * prod (p^e + 1) = 2^(a+1) * prod p^e

gives, for every odd prime q in the support,

    sum_{(p,e)} [v_q(p^e+1) - e * [q == p]] x_{p,e}
        = -v_q(2^a + 1),

and for q = 2,

    sum_{(p,e)} v_2(p^e + 1) x_{p,e} = a + 1.

Sound truncation
----------------
The support of a solution is closed: every prime divisor of 2^a+1 and of
every p^e+1 (p in the support) is itself in the support.  With every
component bounded by B, the support lies in the finite closure C of the
seed primes under "odd prime factors of p^e+1 with p^e <= B".  We therefore
use rows = C and columns = {(p,e): p in C, p^e <= B}.  Any component whose
successor has a prime factor outside C cannot occur, so it is forced to 0
by construction (or simply not generated).

If the largest seed prime exceeds B, then no unitary perfect number with
binary exponent a has all odd components <= B: the seed prime must be a
component base.  This is reported by ``build_instance`` as an immediate
exclusion instead of an ILP.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Iterable

from ortools.sat.python import cp_model

import upn


@dataclass
class IlpInstance:
    a: int
    bound: int
    rows: list[int]
    columns: list[tuple[int, int]]
    coeffs: dict[int, dict[tuple[int, int], int]] = field(default_factory=dict)
    rhs: dict[int, int] = field(default_factory=dict)
    seed_valuations: dict[int, int] = field(default_factory=dict)
    closure: list[int] = field(default_factory=list)
    # A true exclusion discovered while building (e.g. seed prime > bound).
    immediate_exclusion: str | None = None


def support_closure(a: int, bound: int) -> list[int]:
    """Return the closure of the seed primes under successor prime factors.

    Only successor primes of prime powers p^e <= bound are explored.
    The result is a sorted list of odd primes.
    """
    seed = 2**a + 1
    start = {q for q in upn.factorization(seed) if q != 2}
    closed: set[int] = set(start)
    frontier = sorted(start)
    while frontier:
        p = frontier.pop()
        q = p
        e = 1
        while q <= bound:
            for r in upn.factorization(q + 1):
                if r != 2 and r not in closed:
                    closed.add(r)
                    frontier.append(r)
            q *= p
            e += 1
    return sorted(closed)


def build_instance(a: int, bound: int) -> IlpInstance:
    """Build the exact ILP data for fixed a and component bound."""
    if a < 1:
        raise ValueError("a must be positive")
    if bound < 3:
        raise ValueError("bound must be at least 3")

    seed = 2**a + 1
    seed_fac = {p: e for p, e in upn.factorization(seed).items() if p != 2}
    max_seed = max(seed_fac)

    if max_seed > bound:
        # The seed prime is in the support, so it is a component base, and
        # its component p^e has p^e >= p > bound.  No solution in the box.
        return IlpInstance(
            a=a,
            bound=bound,
            rows=[],
            columns=[],
            immediate_exclusion=(
                f"seed prime {max_seed} > bound {bound}; "
                "no solution with all odd components <= bound"
            ),
        )

    closure = support_closure(a, bound)
    closure_set = set(closure)

    columns: list[tuple[int, int]] = []
    for p in closure:
        q = p
        e = 1
        while q <= bound:
            columns.append((p, e))
            q *= p
            e += 1
    columns.sort()

    coeffs: dict[int, dict[tuple[int, int], int]] = {q: {} for q in closure}
    for (p, e) in columns:
        val = p**e + 1
        for q, v in upn.factorization(val).items():
            if q == 2:
                continue
            if q not in closure_set:
                # Cannot happen: closure explored p^e <= bound, and this
                # column satisfies that.
                raise AssertionError(f"closure missed {q} from {p}^{e}+1")
            coeffs[q][(p, e)] = coeffs[q].get((p, e), 0) + v
        coeffs[p][(p, e)] = coeffs[p].get((p, e), 0) - e

    seed_vals = {q: seed_fac.get(q, 0) for q in closure}
    rhs = {q: -seed_vals[q] for q in closure}

    return IlpInstance(
        a=a,
        bound=bound,
        rows=closure,
        columns=columns,
        coeffs=coeffs,
        rhs=rhs,
        seed_valuations=seed_vals,
        closure=closure,
    )


def solve_raw(
    inst: IlpInstance,
    *,
    time_limit: float = 60.0,
    workers: int = 8,
    fixed_component: tuple[int, int] | None = None,
    excluded_components: Iterable[tuple[int, int]] = (),
    max_solutions: int = 1,
    repeated_count: int | None = None,
    max_components: int | None = None,
    quotient_prime_count: int | None = None,
    forced_components: Iterable[tuple[int, int]] = (),
) -> tuple[list[list[tuple[int, int]]], str]:
    """Solve the ILP and return (selected component sets, status name)."""
    if inst.immediate_exclusion is not None:
        return [], "IMMEDIATE_EXCLUSION"

    model = cp_model.CpModel()
    x = {pe: model.NewBoolVar(f"x_{pe[0]}_{pe[1]}") for pe in inst.columns}

    for q in inst.rows:
        terms = []
        for pe, coeff in inst.coeffs[q].items():
            if coeff:
                terms.append(coeff * x[pe])
        model.Add(sum(terms) == inst.rhs[q])

    t_terms = []
    for pe in inst.columns:
        t = upn.dyadic_cost(pe)
        if t:
            t_terms.append(t * x[pe])
    model.Add(sum(t_terms) == inst.a + 1)

    by_prime: dict[int, list[tuple[int, int]]] = {}
    for pe in inst.columns:
        by_prime.setdefault(pe[0], []).append(pe)
    for pes in by_prime.values():
        model.Add(sum(x[pe] for pe in pes) <= 1)

    if fixed_component is not None:
        if fixed_component not in x:
            raise ValueError(f"{fixed_component} is not a column")
        model.Add(x[fixed_component] == 1)

    for pe in excluded_components:
        if pe in x:
            model.Add(x[pe] == 0)

    for pe in forced_components:
        if pe not in x:
            raise ValueError(f"{pe} is not a column")
        model.Add(x[pe] == 1)

    if max_components is not None:
        if max_components < 1:
            raise ValueError("max_components must be positive")
        model.Add(sum(x.values()) <= max_components)

    if repeated_count is not None:
        if repeated_count < 0:
            raise ValueError("repeated_count must be nonnegative")
        y = {}
        for p, pes in by_prime.items():
            reps = [pe for pe in pes if pe[1] >= 2]
            y[p] = model.NewBoolVar(f"rep_{p}")
            if reps:
                model.Add(sum(x[pe] for pe in reps) == y[p])
            else:
                model.Add(y[p] == 0)
        model.Add(sum(y.values()) == repeated_count)

    if quotient_prime_count is not None:
        # Xc = number of distinct prime factors of n / (2^a * (2^a + 1)).
        # v_p(quotient) = e_p - v_p(2^a + 1), so p occurs iff some selected
        # exponent of p strictly exceeds the seed valuation s_p.
        if quotient_prime_count < 0:
            raise ValueError("quotient_prime_count must be nonnegative")
        z = {}
        for p, pes in by_prime.items():
            sp = inst.seed_valuations.get(p, 0)
            above = [pe for pe in pes if pe[1] > sp]
            z[p] = model.NewBoolVar(f"quo_{p}")
            if above:
                model.Add(sum(x[pe] for pe in above) == z[p])
            else:
                model.Add(z[p] == 0)
        model.Add(sum(z.values()) == quotient_prime_count)

    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = time_limit
    solver.parameters.num_search_workers = workers
    if max_solutions > 1:
        solver.parameters.enumerate_all_solutions = True
        solver.parameters.num_search_workers = 1

    solutions: list[list[tuple[int, int]]] = []
    seen: set[tuple[tuple[int, int], ...]] = set()

    class Collector(cp_model.CpSolverSolutionCallback):
        def on_solution_callback(self):
            chosen = sorted(pe for pe, var in x.items() if self.Value(var))
            key = tuple(chosen)
            if key not in seen:
                seen.add(key)
                solutions.append(chosen)
            if len(solutions) >= max_solutions:
                self.StopSearch()

    status = solver.Solve(model, Collector())
    return solutions, solver.StatusName(status)


def solve(inst: IlpInstance, **kwargs) -> list[list[tuple[int, int]]]:
    """Solve and return only the selected component sets."""
    return solve_raw(inst, **kwargs)[0]


def solve_one(inst: IlpInstance, **kwargs) -> dict:
    """Solve and return a JSON-friendly result with exact verification."""
    kwargs.setdefault("max_solutions", 1)
    sols, status = solve_raw(inst, **kwargs)
    out = {
        "a": inst.a,
        "bound": inst.bound,
        "closure_size": len(inst.closure),
        "columns": len(inst.columns),
        "rows": len(inst.rows),
        "status": status,
        "immediate_exclusion": inst.immediate_exclusion,
        "solutions_found": len(sols),
        "solutions": [],
        "verified": [],
    }
    for comps in sols:
        n = (2**inst.a) * upn.reconstruct(comps)
        cert = upn.check(n)
        out["solutions"].append(
            {
                "components": [[p, e] for p, e in comps],
                "n": str(n),
                "verification": cert,
            }
        )
        out["verified"].append(bool(cert["ok"]))
    return out
