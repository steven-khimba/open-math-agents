"""Audit the standalone path theorem using a compiled OpenAI abc checkout."""
from argparse import ArgumentParser
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

SOURCE = Path(__file__).with_name("H2ABCPaths.lean")
SIDE = SOURCE.with_name("H2ABCSideProduct.lean")
LINK = """
namespace Erdos1052Paths
theorem using_classical : H2 → H3 → SmallBaseFiniteness :=
  main (of_classical OAI.NumberTheory.ABC.abc.variants.lt_constant_mul)
#print axioms using_classical
end Erdos1052Paths
namespace SuccessorPower
open OAI.NumberTheory.ABC
theorem linked_bound (d : ℕ) (hd : 0 < d) :
    ∃ B : ℕ, ∀ z X b u q i j w : ℕ, 0 < z → z < 1269 → 0 < X →
    (∃ h : ℕ, X = 2 ^ h ∨ X = z ^ h) →
    2 ≤ q → 0 < b → b ≤ u → X + b = u * q →
    u * (q+1) = 2^i * z^j * w → X * w ^ d ≤ q ^ d → X ≤ B :=
  bounded_of_advantage OAI.NumberTheory.ABC.abc.variants.lt_constant_mul d hd
#print axioms linked_bound
end SuccessorPower
"""


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, help="directory with the OAI Lean project")
    args = parser.parse_args()
    project = args.project.resolve()
    module = project / ".lake/build/lib/lean/OAI/NumberTheory/ABC/Main.olean"
    if not module.is_file():
        raise SystemExit(f"Build OAI.NumberTheory.ABC.Main first. Missing {module}")
    env = os.environ.copy()
    local = project / ".build/toolchain/bin"
    if (local / "lake").exists():
        env["PATH"] = str(local) + os.pathsep + env["PATH"]
    with TemporaryDirectory() as tmp:
        proof = Path(tmp) / "Linked.lean"
        side = SIDE.read_text()
        side_imports, sep, body = side.partition("/-!")
        if not sep or "import " in body:
            raise ValueError("Check standalone Lean imports")
        proof.write_text(
            "import OAI.NumberTheory.ABC.Main\n" + side_imports + SOURCE.read_text()
            + "\n/-" + body + LINK
        )
        result = subprocess.run(
            ["lake", "env", "lean", "-j2", "-DautoImplicit=false", str(proof)],
            cwd=project, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env,
        )
        print(result.stdout)
        result.check_returncode()
        for theorem in ("Erdos1052Paths.using_classical", "SuccessorPower.linked_bound"):
            audit = f"'{theorem}' depends on axioms:"
            if audit not in result.stdout:
                raise SystemExit(f"No axiom report for {theorem}")
            report = result.stdout.split(audit, 1)[1].strip().split("]", 1)[0]
            names = {name.strip() for name in report.lstrip("[").split(",")}
            if names != {"propext", "Classical.choice", "Quot.sound"}:
                raise SystemExit(f"Unexpected axiom report {report}")


if __name__ == "__main__":
    main()
