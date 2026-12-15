#!/usr/bin/env python3
"""Create a certificate-backed, non-executable 171-item a=55 frontier view."""

from argparse import ArgumentParser
from hashlib import sha256
import json
import os
from pathlib import Path
import stat
from subprocess import PIPE, TimeoutExpired, run
import sys
import tempfile


if sys.flags.optimize != 0:
    raise RuntimeError("certified derived 171 frontier refuses optimised Python")


DIRECTORY = Path(__file__).resolve().parent
SOURCE_PATH = (
    DIRECTORY / "checkpoints" /
    "a55-certified-derived-frontier-177-20261206-01.json"
)
SOURCE_SHA256 = "c718787b4b3bf150ec3b5f300c8db986591b9d2262aa8f657a6245029cd6309f"
SOURCE_DIGEST = "3e09bc69966705b5e138bdb3b993700b18d33fec2b1224255db0464b218963af"
SOURCE_WORK_SHA256 = "d643d973f7d1cac0b04b50292901be713360990b0710ef430cc07c29968c868a"
DEFAULT_OUTPUT = (
    DIRECTORY / "checkpoints" /
    "a55-certified-derived-frontier-171-20261206-01.json"
)
CERTIFICATE_TIMEOUT_SECONDS = 240
EXPECTED_SOURCE_ITEMS = 177
EXPECTED_REMAINING_ITEMS = 171
EXPECTED_SOURCE_KINDS = {"candidate_continuation": 7, "state": 170}
EXPECTED_REMAINING_KINDS = {"candidate_continuation": 7, "state": 164}

CERTIFICATES = (
    {
        "name": "short_cursor_state_closure",
        "script": DIRECTORY / "erdos1052-a55-short-cursor-state-closure-replay.py",
        "script_sha256": "a24d8d6ba7f0fc47d5e56382315303ac36a6d0b71b28deeccad948954f48ad3b",
        "note": DIRECTORY / "erdos1052-a55-short-cursor-state-closure-new.md",
        "note_sha256": "07f766fa98651a496f9f7c6b67f74ce4542b4e243f324e3251ee2b74d59f3463",
        "indices": [86],
        "expected_final_line": (
            "a55 short-cursor state closure: PASS "
            "(frontier index 86; 8 operations; rows 313,315,317; "
            "final exact upper-bound closure; max factor input 83 bits)"
        ),
    },
    {
        "name": "three_small_dfs_closures",
        "script": DIRECTORY / "erdos1052-a55-three-small-dfs-closures-replay.py",
        "script_sha256": "569d42523af3b3a4dcd9703b9e637e4fa27ea7808b0f5f1e031efcede04cf131",
        "note": DIRECTORY / "erdos1052-a55-three-small-dfs-closures-new.md",
        "note_sha256": "647d089edd2a840603ea14e1f6b40e832704effec9c7cbc7f57ec08ec45424d8",
        "indices": [144, 173, 176],
        "expected_final_line": (
            "a55 three small DFS closures: PASS "
            "(frontier indices 144,173,176; operations 5,8,5; "
            "logical remainder 173; max factor input 67 bits)"
        ),
    },
    {
        "name": "two_new_bounded_dfs_closures",
        "script": DIRECTORY / "erdos1052-a55-two-new-bounded-dfs-closures-replay.py",
        "script_sha256": "f034efa52b98b419900dc149b029c7a45a19c49abb826a95b69ad12f340b8f33",
        "note": DIRECTORY / "erdos1052-a55-two-new-bounded-dfs-closures-new.md",
        "note_sha256": "cfb8f748b3ded73b97c87860dda2431e045657f1d67e3afac18b3e210f2c96a7",
        "indices": [170, 175],
        "expected_final_line": (
            "a55 two new bounded DFS closures: PASS "
            "(frontier indices 170,175; operations 29,22; "
            "logical remainder 171; max factor input 63 bits)"
        ),
    },
)

REMOVALS = (
    (86, "3e46349de0d249c0e7563689ebe8ddf7b41809172bb5edc30aa59ae502182e04",
     "8d607e4b447adb15a8a862bd4a5cd4a8ee83e4deb6ec46d5ac93b6be43be31c3",
     "short_cursor_state_closure"),
    (144, "dd7dabff4b2005c05f99d184d491fe9f1024aa6ece9647b8661eba359be8ed16",
     "b18f06abc80b74c479c00c76186242d647811595cc104b88233436cc207b406c",
     "three_small_dfs_closures"),
    (170, "63bc9d69ff972a178870fafd1f6db810b1542fa306d5e03104096be46f095e17",
     "9e9344b4eb48c133eb715f0a3996f01ee00c71645222a7e322653cc431b86f4d",
     "two_new_bounded_dfs_closures"),
    (173, "2787a9c48a891b06058b1ff93f66a30cc801ead2e7af3e05ce52bdea2ba71df3",
     "a7df67b4eb54d2395da1546914993eeab4264b6d8f32753aa250f9fb0772b339",
     "three_small_dfs_closures"),
    (175, "ad465eac43ce602c3b25e68783585a8a1cdca01854b4d9af535ecaa4240e9e7b",
     "9a160d309b8953fe17c275b2b340e773913d396682e24dbef2e2ee17fbce9471",
     "two_new_bounded_dfs_closures"),
    (176, "d4b0505eaeb39fe1c2d730b26e067059cf857bd34aa3258092c8fbe55f86ec21",
     "7687f19cf3e8eace72d1d19fd7b2349eb93f40cb1645559b24ef8c1c8a753a40",
     "three_small_dfs_closures"),
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def canonical_bytes(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":"),
                       ensure_ascii=True, allow_nan=False) + "\n").encode("ascii")


def canonical_digest(value):
    return sha256(json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=True,
        allow_nan=False,
    ).encode("ascii")).hexdigest()


def file_sha(path):
    value = sha256()
    with open(path, "rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            value.update(chunk)
    return value.hexdigest()


def kind_census(items):
    result = {}
    for item in items:
        result[item["kind"]] = result.get(item["kind"], 0) + 1
    return result


def load_source():
    require(SOURCE_PATH.is_file() and not SOURCE_PATH.is_symlink(),
            "source artefact is absent or symlinked")
    require(file_sha(SOURCE_PATH) == SOURCE_SHA256, "source artefact changed")
    source = json.loads(SOURCE_PATH.read_text(encoding="ascii"))
    require(source["schema"] == "erdos1052-a55-certified-derived-frontier-177-v1",
            "source schema changed")
    require(source["status"] == "non_executable_research_artefact",
            "source status changed")
    require(source["scope"]["execution_prohibited"] is True,
            "source execution prohibition changed")
    require(source["digest"] == SOURCE_DIGEST, "source digest changed")
    require(canonical_digest({
        key: value for key, value in source.items() if key != "digest"
    }) == SOURCE_DIGEST, "source digest is invalid")
    derived = source["derived_frontier"]
    require(derived["work_items"] == len(derived["items"]) == EXPECTED_SOURCE_ITEMS,
            "source item count changed")
    require(derived["work_sha256"] == SOURCE_WORK_SHA256 ==
            canonical_digest(derived["items"]), "source work digest changed")
    require(kind_census(derived["items"]) == EXPECTED_SOURCE_KINDS,
            "source kind census changed")
    return source


def run_certificate(specification):
    require(file_sha(specification["script"]) == specification["script_sha256"],
            f"certificate script changed: {specification['script'].name}")
    require(file_sha(specification["note"]) == specification["note_sha256"],
            f"certificate note changed: {specification['note'].name}")
    environment = dict(os.environ)
    environment["PYTHONHASHSEED"] = "0"
    try:
        result = run(
            [sys.executable, "-I", str(specification["script"])],
            cwd=DIRECTORY, env=environment, stdout=PIPE, stderr=PIPE,
            text=True, timeout=CERTIFICATE_TIMEOUT_SECONDS, check=False,
        )
    except (OSError, TimeoutExpired) as error:
        raise ValueError(f"certificate execution failed: {error}") from error
    require(result.returncode == 0,
            f"certificate failed: {specification['name']}: {result.stderr[-1000:]}")
    require(not result.stderr.strip(),
            f"certificate emitted stderr: {specification['name']}")
    lines = result.stdout.splitlines()
    require(lines and lines[-1] == specification["expected_final_line"],
            f"certificate success marker mismatch: {specification['name']}")
    return {
        "name": specification["name"],
        "script": specification["script"].name,
        "script_sha256": specification["script_sha256"],
        "note": specification["note"].name,
        "note_sha256": specification["note_sha256"],
        "source_indices": specification["indices"],
        "exit_status": result.returncode,
        "stdout_sha256": sha256(result.stdout.encode("utf-8")).hexdigest(),
        "final_line": lines[-1],
    }


def build_artefact(source, certificates):
    items = source["derived_frontier"]["items"]
    removed_indices = {record[0] for record in REMOVALS}
    require(len(removed_indices) == len(REMOVALS) == 6,
            "removal indices are not six distinct items")
    certified_indices = {
        index for certificate in CERTIFICATES for index in certificate["indices"]
    }
    require(certified_indices == removed_indices,
            "certificate and removal index sets differ")
    removed = []
    for source_index, state_id, work_sha256, certificate_name in REMOVALS:
        item = items[source_index]
        require(item["kind"] == "state", "removal is not a stable state")
        require(item["state"]["id"] == state_id, "removal state changed")
        require(canonical_digest(item) == work_sha256, "removal work changed")
        removed.append({
            "source_index": source_index,
            "kind": item["kind"],
            "state_id": state_id,
            "work_sha256": work_sha256,
            "certificate": certificate_name,
        })
    remaining = [
        item for index, item in enumerate(items) if index not in removed_indices
    ]
    require(len(remaining) == EXPECTED_REMAINING_ITEMS,
            "remaining item count changed")
    require(kind_census(remaining) == EXPECTED_REMAINING_KINDS,
            "remaining kind census changed")
    artefact = {
        "schema": "erdos1052-a55-certified-derived-frontier-171-v1",
        "status": "non_executable_research_artefact",
        "scope": {
            "claim": (
                "six stable states in the pinned 177-item source are fully "
                "closed by three exact bounded DFS certificate replays"
            ),
            "execution_prohibited": True,
            "not_claimed": [
                "the remaining 171 items are solved",
                "this document is a production-runner checkpoint",
                "removing work items is a verified persisted runner transition",
                "the a=55 case or Erdos 1052 is solved",
            ],
        },
        "source": {
            "artefact": str(SOURCE_PATH.relative_to(DIRECTORY)),
            "artefact_schema": source["schema"],
            "artefact_sha256": SOURCE_SHA256,
            "artefact_digest": SOURCE_DIGEST,
            "work_items": EXPECTED_SOURCE_ITEMS,
            "work_sha256": SOURCE_WORK_SHA256,
            "generator": Path(__file__).name,
        },
        "certificates": certificates,
        "removed": removed,
        "derived_frontier": {
            "work_items": len(remaining),
            "work_sha256": canonical_digest(remaining),
            "items": remaining,
        },
    }
    artefact["digest"] = canonical_digest(artefact)
    return artefact


def write_new_immutable(path, artefact):
    path = Path(path).absolute()
    require(not path.exists() and not path.is_symlink(), "refusing to overwrite output")
    requested_parent = path.parent
    require(requested_parent.is_dir() and not requested_parent.is_symlink(),
            "output parent is absent or symlinked")
    parent = requested_parent.resolve(strict=True)
    path = parent / path.name
    require(path.resolve(strict=False) != SOURCE_PATH.resolve(strict=True),
            "output aliases the source artefact")
    require(not path.exists() and not path.is_symlink(), "refusing to overwrite output")
    payload = canonical_bytes(artefact)
    staged = None
    try:
        descriptor, name = tempfile.mkstemp(
            prefix=f".{path.name}.", suffix=".staged", dir=parent)
        staged = Path(name)
        with os.fdopen(descriptor, "wb") as stream:
            stream.write(payload)
            stream.flush()
            os.fsync(stream.fileno())
        os.chmod(staged, stat.S_IRUSR | stat.S_IRGRP | stat.S_IROTH)
        os.link(staged, path)
        directory_descriptor = os.open(parent, os.O_RDONLY)
        try:
            os.fsync(directory_descriptor)
        finally:
            os.close(directory_descriptor)
    finally:
        if staged is not None and staged.exists():
            staged.unlink()
    require(path.read_bytes() == payload, "published output bytes changed")
    require(path.stat().st_mode & 0o222 == 0, "published output is writable")
    return sha256(payload).hexdigest()


def generate(path=DEFAULT_OUTPUT, certificate_runner=run_certificate):
    source_before = SOURCE_PATH.read_bytes()
    protected = {
        specification["script"]: file_sha(specification["script"])
        for specification in CERTIFICATES
    } | {
        specification["note"]: file_sha(specification["note"])
        for specification in CERTIFICATES
    }
    source = load_source()
    certificates = [certificate_runner(specification) for specification in CERTIFICATES]
    require(SOURCE_PATH.read_bytes() == source_before,
            "certificate replay changed source artefact")
    require(all(file_sha(path_) == digest for path_, digest in protected.items()),
            "certificate replay changed a pinned certificate input")
    artefact = build_artefact(source, certificates)
    output_sha256 = write_new_immutable(path, artefact)
    require(SOURCE_PATH.read_bytes() == source_before,
            "generation changed source artefact")
    return artefact, output_sha256


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    arguments = parser.parse_args()
    artefact, output_sha256 = generate(arguments.output)
    print(
        "a55 certified derived 171 frontier: PASS "
        f"(177 - 6 = {artefact['derived_frontier']['work_items']}; "
        f"digest={artefact['digest']}; file_sha256={output_sha256})"
    )


if __name__ == "__main__":
    main()
