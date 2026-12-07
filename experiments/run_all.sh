#!/bin/sh
# Run every experiment that is self-contained in this harness.
# The Lean check needs the pinned toolchain and is run separately (see README).
set -e
cd "$(dirname "$0")"

echo "== unit tests =="
python3 -m unittest discover -s tests

echo "== ILP vs brute force =="
python3 brute_force_check.py

echo "== E1: K=3 one-repeat closure scan =="
python3 e1_k3.py

echo "== E1b: boundary sweep =="
python3 e1b_boundary_sweep.py --bound 1000000

echo "== E3: exhaustive range =="
python3 e3a_exhaustive_range.py --n-max 1000000

echo "== E3: inequality audit =="
python3 audit_inequalities.py

echo "== E4: box search =="
python3 e4_upn_search.py --bound 1000000

echo "== E5: exchanges =="
python3 e5_exchange.py

echo "== E8: abstract construction =="
python3 e8_abstract_model.py

echo "== E9: cyclotomic equations =="
python3 e9_cyclotomic.py

echo "== odd-part sieve =="
python3 m_sieve.py --m-max 100000000

echo "== width search =="
python3 e2_width_search.py --a-max 40 --w-max 12

echo "all experiments finished"
