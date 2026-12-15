#!/usr/bin/env python3
"""Create a certificate-backed, non-executable 165-item a=55 frontier view."""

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
    raise RuntimeError("certified derived 165 frontier refuses optimised Python")


DIRECTORY = Path(__file__).resolve().parent
SOURCE_PATH = DIRECTORY / "checkpoints" / \
    "a55-certified-derived-frontier-167-20261206-01.json"
SOURCE_SHA256 = "a4127455877fe1f9f6caec71606998ea5419374363edb91cfeded4147c84d8f3"
SOURCE_DIGEST = "9793c7e5e0b4597321558e259a457459feec4612a399ab550403939156d6a65b"
SOURCE_WORK_SHA256 = "a26087248c51af120342be33c4274d293b9dc19ab29b49c95207c21f8c441627"
DEFAULT_OUTPUT = DIRECTORY / "checkpoints" / \
    "a55-certified-derived-frontier-165-20261206-01.json"
CERTIFICATE_TIMEOUT_SECONDS = 300
EXPECTED_SOURCE_ITEMS = 167
EXPECTED_REMAINING_ITEMS = 165
EXPECTED_SOURCE_KINDS = {"candidate_continuation": 7, "state": 160}
EXPECTED_REMAINING_KINDS = {"candidate_continuation": 7, "state": 158}
PRIOR_SOURCE_177_REMOVALS = (86, 144, 165, 166, 170, 171, 172, 173, 175, 176)

CERTIFICATES = (
    {
        "name": "index159_bounded_dfs_closure",
        "script": DIRECTORY / "erdos1052-a55-index159-bounded-dfs-closure-replay.py",
        "script_sha256": "df72f05dc42a1f77901228bfd6bf50132a22fcab12d9a4cc123d865b3070f027",
        "note": DIRECTORY / "erdos1052-a55-index159-bounded-dfs-closure-new.md",
        "note_sha256": "56ebbae611348efb4c3b52d1e63070b8668fe0ffe25d1a7c9b7650e814268b85",
        "source_177_indices": [159],
        "expected_final_line": (
            "a55 index159 bounded DFS closure: PASS "
            "(15 operations; logical remainder 166; max factor input 70 bits)"
        ),
    },
    {
        "name": "index151_bounded_dfs_closure",
        "script": DIRECTORY / "erdos1052-a55-index151-bounded-dfs-closure-replay.py",
        "script_sha256": "ca936239ab1fb4819f6438097e754425dce8a70867be2b87ad31e94f1c3f0b33",
        "note": DIRECTORY / "erdos1052-a55-index151-bounded-dfs-closure-new.md",
        "note_sha256": "82dfc22460691cea4fbcb86f9d4a899689c6c5786e34aca68839ccb935a7cd34",
        "source_177_indices": [151],
        "expected_final_line": (
            "a55 index151 bounded DFS closure: PASS "
            "(7 operations; logical remainder 165; max factor input 65 bits)"
        ),
    },
)

REMOVALS_177 = (
    (151, "4e3c381c7740cf6731d6a34631ec623203e6e8c0e9eaf59f20e28c8020aae549",
     "1cf018c867b151ded8784f28a9847ae9c703d357026187eea1e017322c986d53",
     "index151_bounded_dfs_closure"),
    (159, "96875f4e0bb37ff51dcacb6c7fa98943292ec36219ed825238cfa56eaf614256",
     "63ac404aa665f32442d23a98965c5006e87f6bb2c9faed9fb2606ab99da521af",
     "index159_bounded_dfs_closure"),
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
    require(source["schema"] == "erdos1052-a55-certified-derived-frontier-167-v1",
            "source schema changed")
    require(source["status"] == "non_executable_research_artefact" and
            source["scope"]["execution_prohibited"] is True,
            "source non-executable status changed")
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
    prior = tuple(record["source_177_index"] for record in source["removed"])
    require(prior == (165, 166, 171, 172),
            "source 177-to-167 removal lineage changed")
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
        "source_177_indices": specification["source_177_indices"],
        "exit_status": result.returncode,
        "stdout_sha256": sha256(result.stdout.encode("utf-8")).hexdigest(),
        "final_line": lines[-1],
    }


def source_167_index(source_177_index):
    return source_177_index - sum(
        prior < source_177_index for prior in PRIOR_SOURCE_177_REMOVALS)


def identify_removals(source):
    items = source["derived_frontier"]["items"]
    records = []
    for source_177_index, state_id, work_sha256, certificate in REMOVALS_177:
        matches = [
            index for index, item in enumerate(items)
            if item["kind"] == "state" and item["state"]["id"] == state_id and
            canonical_digest(item) == work_sha256
        ]
        require(len(matches) == 1,
                f"source identity has {len(matches)} matches: {source_177_index}")
        expected = source_167_index(source_177_index)
        require(matches[0] == expected,
                f"source ordering map changed: {source_177_index}")
        records.append({
            "source_167_index": expected,
            "source_177_index": source_177_index,
            "kind": "state",
            "state_id": state_id,
            "work_sha256": work_sha256,
            "certificate": certificate,
        })
    require(len({record["source_167_index"] for record in records}) == 2,
            "mapped source indices are not distinct")
    return records


def build_artefact(source, certificates):
    certified = {
        index for specification in CERTIFICATES
        for index in specification["source_177_indices"]
    }
    require(certified == {record[0] for record in REMOVALS_177},
            "certificate and removal identity sets differ")
    removed = identify_removals(source)
    removed_167 = {record["source_167_index"] for record in removed}
    remaining = [
        item for index, item in enumerate(source["derived_frontier"]["items"])
        if index not in removed_167
    ]
    require(len(remaining) == EXPECTED_REMAINING_ITEMS,
            "remaining item count changed")
    require(kind_census(remaining) == EXPECTED_REMAINING_KINDS,
            "remaining kind census changed")
    artefact = {
        "schema": "erdos1052-a55-certified-derived-frontier-165-v1",
        "status": "non_executable_research_artefact",
        "scope": {
            "claim": (
                "two stable states in the pinned 167-item source are fully "
                "closed by exact bounded DFS certificate replays"
            ),
            "execution_prohibited": True,
            "not_claimed": [
                "the remaining 165 items are solved",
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
            "source_177_removed_indices": list(PRIOR_SOURCE_177_REMOVALS),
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
        "a55 certified derived 165 frontier: PASS "
        f"(167 - 2 = {artefact['derived_frontier']['work_items']}; "
        f"digest={artefact['digest']}; file_sha256={output_sha256})"
    )


if __name__ == "__main__":
    main()
