#!/usr/bin/env python3
"""Adversarial replay for the bounded colex-streaming smooth MITM."""

from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product as cartesian_product
import json
from math import gcd, prod
from pathlib import Path
from random import Random
import shutil
from subprocess import PIPE, run
import sys
from tempfile import TemporaryDirectory

if sys.flags.optimize != 0:
    raise RuntimeError("colex streaming replay refuses optimised Python")

DIRECTORY = Path(__file__).resolve().parent
STREAM_PATH = DIRECTORY / "erdos1052-smooth-mitm-colex-streaming-new.py"
SELECTIVE_PATH = DIRECTORY / "erdos1052-smooth-mitm-interval-selective.py"
BASE_PATH = DIRECTORY / "erdos1052-a55-saved-head-smooth-mitm-replay.py"
ARTIFACT_PATH = DIRECTORY / "erdos1052-a55-saved-head-smooth-mitm-selective-artifact.json"
SELECTIVE_SHA256 = "90eff566d162b69a5645004dd711acebf6746279ffb9f2b7a34e39553095c020"
BASE_SHA256 = "c5dd395c43fd6f33d1aa9047446df457d7791a188bdb7830a5738c42f67d26fd"
ARTIFACT_SHA256 = "98f95d8b82415d2324f96e59803c22e67babf403b614dd0565d57628b9428542"
STREAM_SHA256 = "38160ba13749c4808ef11d6ce685d55581483139a7b63774191a97bce35c0e0c"
EXPECTED_ENDPOINT = (
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0,
    0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1,
)


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def canonical_bytes(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True, allow_nan=False).encode("ascii")


def load_module(name, path):
    specification = spec_from_file_location(name, path)
    require(specification is not None and specification.loader is not None,
            f"cannot load {path.name}")
    module = module_from_spec(specification)
    specification.loader.exec_module(module)
    return module


def brute(factors, cap, minimum, maximum, compulsory, forbidden, start, stop):
    consumed = []
    for vector in cartesian_product(*[range(bound + 1) for _, bound in factors]):
        value = prod(base ** exponent
                     for (base, _), exponent in zip(factors, vector))
        if value <= cap and tuple(reversed(start)) <= tuple(reversed(vector)) \
                <= tuple(reversed(stop)):
            consumed.append((tuple(vector), value))
    consumed.sort(key=lambda item: tuple(reversed(item[0])))
    lower, upper = -(-(minimum + 1) // 2), (maximum + 1) // 2
    interval = [item for item in consumed if lower <= item[1] <= upper]
    cursor = [(vector, value, 2 * value - 1) for vector, value in interval
              if gcd(2 * value - 1, compulsory) == 1]
    accepted = [item for item in cursor if gcd(item[2] + 1, forbidden) == 1]
    return consumed, interval, cursor, accepted


def event_rows(store, manifest, compulsory, forbidden):
    interval, cursor, accepted = [], [], []
    for name in manifest["events"]:
        event = json.loads((store / "events" / name).read_text(encoding="ascii"))
        if event["kind"] != "leaf":
            continue
        rows = [(tuple(vector), value, row)
                for vector, value, row in event["interval_rows"]]
        interval.extend((vector, value) for vector, value, _ in rows)
        cursor.extend(item for item in rows if gcd(item[2], compulsory) == 1)
        accepted.extend(item for item in rows
                        if gcd(item[2], compulsory) == 1
                        and gcd(item[2] + 1, forbidden) == 1)
    return interval, cursor, accepted


def small_tests(stream, stream_sha):
    factors, cap, compulsory, forbidden = (
        (3, 4), (5, 3), (7, 2), (11, 1)), 20_000, 15, 77
    valid = [tuple(vector) for vector in cartesian_product(
        *[range(bound + 1) for _, bound in factors])
        if prod(base ** exponent
                for (base, _), exponent in zip(factors, vector)) <= cap]
    valid.sort(key=stream.colex_key)
    random = Random(1052)
    cases = [(valid[0], valid[-1], 1, 39_999),
             ((2, 1, 0, 0), (3, 1, 1, 1), 29, 19_999),
             ((0, 0, 0, 0), (1, 1, 1, 0), 209, 209)]
    for _ in range(250):
        low = random.randrange(len(valid))
        high = random.randrange(low, len(valid))
        first = random.randrange(1, 39_999)
        cases.append((valid[low], valid[high], first,
                      random.randrange(first, 40_000)))
    common = {"factors": factors, "smooth_limit": cap,
              "compulsory": compulsory, "forbidden": forbidden}
    expected_cases = []
    for start, stop, minimum, maximum in cases:
        expected = brute(factors, cap, minimum, maximum, compulsory, forbidden,
                         start, stop)
        expected_cases.append(expected)
        count, _ = stream.count_interval(
            **common, minimum_row=minimum, maximum_row=maximum,
            start_vector=start, stop_vector=stop,
            source_pins={"stream_module_sha256": stream_sha})
        require((count["consumed_count"], count["interval_count"])
                == (len(expected[0]), len(expected[1])),
                "count-only result differs from exhaustive enumeration")
        require(count["cursor_gcd_count"] is None
                and count["acceptance_gcd_count"] is None,
                "count-only mode invented row-dependent filter counts")
    for index in range(43):
        start, stop, minimum, maximum = cases[index]
        keywords = {
            **common, "minimum_row": minimum, "maximum_row": maximum,
            "start_vector": start, "stop_vector": stop,
            "limits": {"max_chunk_rows": 3},
            "source_pins": {"stream_module_sha256": stream_sha},
        }
        with TemporaryDirectory(prefix="colex-small-") as temporary:
            store = Path(temporary) / "store"
            manifest = stream.initialise_store(store, **keywords)
            for _ in range(10_000):
                if manifest["complete"]:
                    break
                manifest = stream.stream_step(store, **keywords, max_leaf_chunks=2)
            else:
                raise RuntimeError("small stream did not terminate")
            require(stream.load_store(store, **keywords) == manifest,
                    "completed stream did not replay")
            require(event_rows(store, manifest, compulsory, forbidden)
                    == expected_cases[index][1:],
                    "streamed result differs from exhaustive enumeration")
    return len(cases), 43


def crash_tests(stream, stream_sha):
    keywords = {
        "factors": ((3, 4), (5, 3), (7, 2), (11, 1)),
        "smooth_limit": 20_000, "minimum_row": 1, "maximum_row": 39_999,
        "compulsory": 15, "forbidden": 77,
        "start_vector": (0, 0, 0, 0), "stop_vector": (0, 2, 2, 1),
        "limits": {"max_chunk_rows": 3},
        "source_pins": {"stream_module_sha256": stream_sha},
    }
    with TemporaryDirectory(prefix="colex-crash-") as temporary:
        root, store = Path(temporary), Path(temporary) / "store"
        initial = stream.initialise_store(store, **keywords)
        old = (store / "manifest.json").read_bytes()
        advanced = stream.stream_step(store, **keywords)
        require(advanced["next_sequence"] > 0, "step made no progress")
        (store / "manifest.json").write_bytes(old)
        require(stream.load_store(store, **keywords) == initial,
                "orphan event advanced stale manifest")
        require(stream.stream_step(store, **keywords) == advanced,
                "retry did not reuse identical orphan event")
        changed = dict(keywords)
        changed["forbidden"] = 79
        try:
            stream.load_store(store, **changed)
        except stream.IntegrityError:
            pass
        else:
            raise RuntimeError("cross-input store reuse succeeded")
        for mode in ("missing", "event-tampered", "manifest-tampered"):
            copy = root / mode
            shutil.copytree(store, copy)
            if mode == "missing":
                (copy / "events" / advanced["events"][0]).unlink()
            elif mode == "event-tampered":
                path = copy / "events" / advanced["events"][0]
                event = json.loads(path.read_text(encoding="ascii"))
                event["previous_digest"] = "0" * 64
                path.write_bytes(canonical_bytes(event) + b"\n")
            else:
                path = copy / "manifest.json"
                manifest = json.loads(path.read_text(encoding="ascii"))
                manifest["next_sequence"] += 1
                path.write_bytes(canonical_bytes(manifest) + b"\n")
            try:
                stream.load_store(copy, **keywords)
            except stream.IntegrityError:
                pass
            else:
                raise RuntimeError(f"{mode} store was accepted")

    # A byte-limited leaf is split even though its row count is below the row
    # ceiling; an exact-vector leaf that cannot fit fails with a specific,
    # irreducible quota result rather than looping.
    byte_common = {
        "factors": ((3, 4), (5, 3)), "smooth_limit": 100_000,
        "minimum_row": 1, "maximum_row": 199_999,
        "compulsory": 7, "forbidden": 11,
        "start_vector": (0, 0), "stop_vector": (4, 3),
        "source_pins": {"stream_module_sha256": stream_sha},
    }
    with TemporaryDirectory(prefix="colex-byte-split-") as temporary:
        keywords = {**byte_common, "limits": {"max_chunk_bytes": 1200}}
        manifest = stream.initialise_store(temporary, **keywords)
        while not manifest["complete"]:
            manifest = stream.stream_step(temporary, **keywords)
        require(any(json.loads((Path(temporary) / "events" / name).read_text(
            encoding="ascii"))["kind"] == "split" for name in manifest["events"]),
                "byte quota did not cause an ordered split")
    with TemporaryDirectory(prefix="colex-byte-irreducible-") as temporary:
        keywords = {**byte_common, "limits": {"max_chunk_bytes": 900},
                    "start_vector": (0, 0), "stop_vector": (0, 0)}
        stream.initialise_store(temporary, **keywords)
        try:
            stream.stream_step(temporary, **keywords)
        except stream.QuotaExceeded as error:
            require(str(error) == "irreducible leaf exceeds chunk byte quota",
                    "irreducible byte failure used the wrong outcome")
        else:
            raise RuntimeError("irreducible oversized leaf was accepted")


def terminal_vector(factors, cap):
    vector, value = [0] * len(factors), 1
    for index in reversed(range(len(factors))):
        base, maximum = factors[index]
        while vector[index] < maximum and value <= cap // base:
            vector[index] += 1
            value *= base
    return tuple(vector), value


def saved_slice(stream, stream_sha):
    require(file_sha(SELECTIVE_PATH) == SELECTIVE_SHA256, "selective pin changed")
    require(file_sha(BASE_PATH) == BASE_SHA256, "base replay pin changed")
    require(file_sha(ARTIFACT_PATH) == ARTIFACT_SHA256, "artifact pin changed")
    base = load_module("colex_stream_base", BASE_PATH)
    decision = json.loads(ARTIFACT_PATH.read_text(encoding="ascii"))["decision"]
    required = ((3, 11), (11, 4), (29, 1), (59, 2), (227, 1), (331, 1),
                (683, 1), (2971, 1), (4999, 1), (5393, 1), (25391, 1),
                (49391, 1), (41275621, 1), (48912491, 1), (7241830529, 1),
                (56089752671707511, 1), (43566774524335144948371487, 1),
                (39170694337062518001758950746875173, 1))
    compulsory, forbidden = prod(base for base, _ in required), 4_555_915
    common = {
        "factors": base.EXPECTED_FACTORS,
        "smooth_limit": decision["smooth_limit"],
        "minimum_row": decision["row_interval"][0],
        "maximum_row": decision["row_interval"][1],
        "compulsory": compulsory, "forbidden": forbidden,
        "start_vector": base.START_VECTOR,
        "stop_vector": tuple(decision["stop_vector"]),
    }
    count, _ = stream.count_interval(
        **common, source_pins={"stream_module_sha256": stream_sha,
                              "selective_module_sha256": SELECTIVE_SHA256,
                              "base_replay_sha256": BASE_SHA256,
                              "selective_artifact_sha256": ARTIFACT_SHA256})
    require((count["consumed_count"], count["interval_count"]) == (18_956, 93),
            "saved-slice count-only totals changed")
    keywords = {
        **common, "limits": {"max_chunk_rows": 25},
        "source_pins": {"stream_module_sha256": stream_sha,
                        "selective_module_sha256": SELECTIVE_SHA256,
                        "base_replay_sha256": BASE_SHA256,
                        "selective_artifact_sha256": ARTIFACT_SHA256},
    }
    with TemporaryDirectory(prefix="colex-a55-saved-") as temporary:
        store = Path(temporary) / "store"
        manifest = stream.initialise_store(store, **keywords)
        while not manifest["complete"]:
            manifest = stream.stream_step(store, **keywords, max_leaf_chunks=2)
        stream.load_store(store, **keywords)
        interval, cursor, accepted = event_rows(
            store, manifest, compulsory, forbidden)
        require((len(interval), len(cursor), len(accepted)) == (93, 87, 87),
                "saved-slice filter totals changed")
        require(stream.digest([[list(v), n] for v, n in interval])
                == decision["interval_sha256"], "saved interval digest changed")
        require(stream.digest([[list(v), n, r] for v, n, r in cursor])
                == decision["cursor_candidates_sha256"],
                "saved cursor digest changed")
        require(stream.digest([[list(v), n, r] for v, n, r in accepted])
                == decision["acceptance_gcd_sha256"],
                "saved acceptance digest changed")
    endpoint, value = terminal_vector(base.EXPECTED_FACTORS,
                                      decision["smooth_limit"])
    require(endpoint == EXPECTED_ENDPOINT and value.bit_length() == 399,
            "whole-suffix endpoint changed")
    return endpoint


def main():
    probe = run([sys.executable, "-O", str(Path(__file__).resolve())],
                stdout=PIPE, stderr=PIPE, text=True, timeout=5, check=False)
    require(probe.returncode != 0
            and "colex streaming replay refuses optimised Python" in probe.stderr
            and "PASS" not in probe.stdout, "optimisation refusal failed")
    stream_sha = file_sha(STREAM_PATH)
    require(stream_sha == STREAM_SHA256, "stream module pin changed")
    stream = load_module("colex_streaming_new", STREAM_PATH)
    counts, streamed = small_tests(stream, stream_sha)
    crash_tests(stream, stream_sha)
    saved_slice(stream, stream_sha)
    print("colex streaming replay: PASS "
          f"({counts} count cases; {streamed} streams; saved 18956/93/87/87; "
          "whole tail not run)")


if __name__ == "__main__":
    main()
