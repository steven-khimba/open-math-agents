"""Rebuild Hargrave v6's cube theorem and apply it to the H2 cube subset."""
import argparse
from hashlib import md5
import os
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory
from zipfile import ZipFile


ARCHIVE_MD5 = "ba167e3a7842dff30c00317a25669a14"


def dependencies(archive, target):
    available = set(archive.namelist())
    modules = {}

    def visit(name):
        member = f"lean/{name}.lean"
        if name in modules or member not in available:
            return
        source = archive.read(member).decode()
        for imports in re.findall(r"^import +([^\n]+)", source, re.M):
            for dependency in imports.split():
                visit(dependency)
        modules[name] = source

    visit(target)
    return modules


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("lake_project", type=Path)
    args = parser.parse_args()
    if md5(args.archive.read_bytes()).hexdigest() != ARCHIVE_MD5:
        parser.error("unexpected Hargrave v6 archive checksum")
    project = args.lake_project.resolve()
    with ZipFile(args.archive) as archive:
        modules = dependencies(archive, "Row6Main")
    assert "Row6Main" in modules
    workspace = Path(__file__).resolve().parents[1]
    bridge = (workspace / "research/erdos1052/erdos1052-h1-hargrave-bridge.lean").read_text()
    integration = Path(__file__).with_name("erdos1052_cube_archive_integration.lean").read_text()
    lake_path = subprocess.check_output(
        ["lake", "env", "printenv", "LEAN_PATH"], cwd=project, text=True
    ).strip()
    paths = [str((project / p).resolve()) for p in lake_path.split(os.pathsep) if p]
    lean = subprocess.check_output(["lake", "env", "which", "lean"],
                                   cwd=project, text=True).strip()
    with TemporaryDirectory(prefix="erdos1052-cube-") as directory:
        folder = Path(directory)
        env = {**os.environ, "LEAN_PATH": os.pathsep.join([directory, *paths])}
        for name, source in modules.items():
            (folder / f"{name}.lean").write_text(source)
        probe = folder / "CubeAudit.lean"
        probe.write_text(
            "import Row6Main\n" + bridge + "\n" + integration.split("\n", 2)[2]
            + "\n#check Row6.theoremP3_unconditional\n"
            "#print axioms Row6.theoremP3_unconditional\n"
        )
        for name in modules:
            print(f"Building {name}", flush=True)
            subprocess.run(
                [lean, "--root=.", "-o", f"{name}.olean", f"{name}.lean"],
                cwd=folder, env=env, check=True,
            )
        subprocess.run([lean, probe.name], cwd=folder, env=env, check=True)
    print(f"Rebuilt {len(modules)} modules and checked the local H2 cube integration")


if __name__ == "__main__":
    main()
