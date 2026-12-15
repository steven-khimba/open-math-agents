#!/usr/bin/env python3
"""Atomic validated sidecar cache for the scoped exponent-55 PARI search."""

from contextlib import contextmanager
from hashlib import sha256
import json
import os
from pathlib import Path
import tempfile
from tempfile import TemporaryDirectory
from uuid import uuid4

from fcntl import LOCK_EX, LOCK_NB, flock


SCHEMA = "erdos1052-a55-pari-cache-v1"
MODULE_PATH = Path(__file__).resolve()
MODULE_SHA256 = sha256(MODULE_PATH.read_bytes()).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(document):
    payload = {key: value for key, value in document.items() if key != "digest"}
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()
    return sha256(encoded).hexdigest()


@contextmanager
def locked(path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(f"{path}.lock", "a+") as stream:
        try:
            flock(stream, LOCK_EX | LOCK_NB)
        except BlockingIOError as error:
            raise RuntimeError(f"PARI cache already in use: {path}") from error
        yield


def atomic_write(path, document):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    document["digest"] = digest(document)
    descriptor, temporary = tempfile.mkstemp(prefix=f".{path.name}.", dir=path.parent)
    try:
        with os.fdopen(descriptor, "w") as stream:
            json.dump(document, stream, sort_keys=True, separators=(",", ":"))
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
        directory = os.open(path.parent, os.O_RDONLY)
        try:
            os.fsync(directory)
        finally:
            os.close(directory)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


class DurablePariCache:
    """Wrap complete factor and prime-power callbacks with durable validation."""

    def __init__(self, path, *, generic_sha256, support_sha256,
                 factor_fallback, classify_fallback, prime_validator,
                 expected_cache_id=None):
        self.path = Path(path)
        self.generic_sha256 = generic_sha256
        self.support_sha256 = support_sha256
        self.factor_fallback = factor_fallback
        self.classify_fallback = classify_fallback
        self.prime_validator = prime_validator
        self.factor_hits = self.classification_hits = self.negative_rechecks = 0
        with locked(self.path):
            if self.path.exists():
                document = self._load()
            else:
                if expected_cache_id is not None:
                    raise FileNotFoundError(f"required PARI cache missing: {self.path}")
                document = {
                    "schema": SCHEMA, "module_sha256": MODULE_SHA256,
                    "generic_sha256": generic_sha256,
                    "support_sha256": support_sha256, "cache_id": str(uuid4()),
                    "factors": {}, "classifications": {},
                }
                self._validate(document, False)
                atomic_write(self.path, document)
        if expected_cache_id is not None:
            require(document["cache_id"] == expected_cache_id, "cache identity mismatch")
        self.document = document

    @property
    def descriptor(self):
        return {"schema": SCHEMA, "module_sha256": MODULE_SHA256,
                "cache_id": self.document["cache_id"]}

    def _load(self):
        with open(self.path) as stream:
            document = json.load(stream)
        self._validate(document)
        return document

    @staticmethod
    def _key(key):
        require(isinstance(key, str) and key.isdigit() and not key.startswith("0"), "bad key")
        value = int(key)
        require(value >= 1 and str(value) == key, "noncanonical key")
        return value

    @staticmethod
    def _factor_structure(value, entry):
        require(isinstance(entry, list), "factor entry must be a list")
        require(bool(entry) == (value != 1), "empty factorisation is valid only for 1")
        factors = []
        for pair in entry:
            require(isinstance(pair, list) and len(pair) == 2, "malformed factor pair")
            base, exponent = pair
            require(type(base) is int and type(exponent) is int
                    and base > 1 and exponent >= 1, "bad factor pair")
            factors.append((base, exponent))
        require(tuple(sorted(factors)) == tuple(factors), "factors not canonical")
        require(len({base for base, _ in factors}) == len(factors), "duplicate factor")
        require(__import__("math").prod(base**exponent for base, exponent in factors) == value,
                "factorisation does not recompose")
        return tuple(factors)

    @staticmethod
    def _classification_structure(value, entry):
        require(isinstance(entry, dict), "malformed classification")
        kind = entry.get("kind")
        if kind == "prime":
            require(set(entry) == {"kind"}, "malformed prime entry")
            return (value, 1)
        if kind == "prime_power":
            require(set(entry) == {"kind", "root", "exponent"}, "malformed power entry")
            root, exponent = entry["root"], entry["exponent"]
            require(type(root) is int and type(exponent) is int
                    and root > 1 and exponent >= 2 and root**exponent == value,
                    "power entry does not recompose")
            return (root, exponent)
        require(kind == "not_prime_power" and set(entry) == {"kind"},
                "bad classification kind")
        return None

    def _validate(self, document, verify_digest=True):
        require(document.get("schema") == SCHEMA, "cache schema mismatch")
        require(document.get("module_sha256") == MODULE_SHA256, "cache module mismatch")
        require(document.get("generic_sha256") == self.generic_sha256, "generic mismatch")
        require(document.get("support_sha256") == self.support_sha256, "support mismatch")
        require(isinstance(document.get("cache_id"), str), "cache identity missing")
        require(isinstance(document.get("factors"), dict), "factors must be object")
        require(isinstance(document.get("classifications"), dict), "classes must be object")
        if verify_digest:
            require(document.get("digest") == digest(document), "cache digest mismatch")
        for key, entry in document["factors"].items():
            self._factor_structure(self._key(key), entry)
        for key, entry in document["classifications"].items():
            self._classification_structure(self._key(key), entry)

    def _merge(self, section, key, entry):
        with locked(self.path):
            current = self._load()
            existing = current[section].get(key)
            require(existing is None or existing == entry, f"conflicting {section} result")
            if existing is None:
                current[section][key] = entry
                atomic_write(self.path, current)
            self.document = current

    def factors(self, value):
        key = str(value)
        entry = self.document["factors"].get(key)
        if entry is None:
            result = tuple(self.factor_fallback(value))
            entry = [[base, exponent] for base, exponent in result]
            factors = self._factor_structure(value, entry)
            require(self.prime_validator(tuple(base for base, _ in factors)), "nonprime factor")
            self._merge("factors", key, entry)
            return result
        factors = self._factor_structure(value, entry)
        require(self.prime_validator(tuple(base for base, _ in factors)), "cached nonprime factor")
        self.factor_hits += 1
        return factors

    def classify_prime_power(self, value):
        key = str(value)
        entry = self.document["classifications"].get(key)
        if entry is None:
            result = self.classify_fallback(value)
            if result is None:
                entry = {"kind": "not_prime_power"}
            elif result == (value, 1):
                entry = {"kind": "prime"}
            else:
                entry = {"kind": "prime_power", "root": result[0], "exponent": result[1]}
            structural = self._classification_structure(value, entry)
            if structural is not None:
                require(self.prime_validator((structural[0],)), "nonprime classification root")
            self._merge("classifications", key, entry)
            return result
        result = self._classification_structure(value, entry)
        if result is None:
            self.negative_rechecks += 1
            require(self.classify_fallback(value) is None, "cached negative classification failed")
        else:
            require(self.prime_validator((result[0],)), "cached classification root nonprime")
        self.classification_hits += 1
        return result


def selftest():
    calls = {"factor": 0, "classify": 0}

    def factor_fallback(value):
        calls["factor"] += 1
        return {1: (), 15: ((3, 1), (5, 1)), 8051: ((83, 1), (97, 1))}[value]

    def classify_fallback(value):
        calls["classify"] += 1
        return {81: (3, 4), 91: None, 101: (101, 1)}[value]

    def prime_validator(values):
        return all(value in {3, 5, 83, 97, 101} for value in values)

    with TemporaryDirectory() as temporary:
        path = Path(temporary) / "pari-cache.json"
        cache = DurablePariCache(
            path, generic_sha256="generic", support_sha256="support",
            factor_fallback=factor_fallback,
            classify_fallback=classify_fallback,
            prime_validator=prime_validator,
        )
        cache_id = cache.descriptor["cache_id"]
        require(cache.factors(1) == (), "factorisation of 1 failed")
        require(cache.factors(8051) == ((83, 1), (97, 1)), "factor miss failed")
        require(cache.factors(8051) == ((83, 1), (97, 1)), "factor hit failed")
        require(calls["factor"] == 2, "factor cache repeated a complete factorisation")
        require(cache.classify_prime_power(101) == (101, 1), "prime classification failed")
        require(cache.classify_prime_power(101) == (101, 1), "prime hit failed")
        require(cache.classify_prime_power(81) == (3, 4), "power classification failed")
        require(cache.classify_prime_power(81) == (3, 4), "power hit failed")
        require(cache.classify_prime_power(91) is None, "negative classification failed")
        require(cache.classify_prime_power(91) is None, "negative hit failed")
        require(calls["classify"] == 4, "unexpected classification recheck count")

        reloaded = DurablePariCache(
            path, generic_sha256="generic", support_sha256="support",
            factor_fallback=lambda _: (_ for _ in ()).throw(RuntimeError("factor rerun")),
            classify_fallback=classify_fallback,
            prime_validator=prime_validator,
            expected_cache_id=cache_id,
        )
        require(reloaded.factors(8051) == ((83, 1), (97, 1)), "reload hit failed")

        before = path.read_bytes()
        replace = os.replace
        try:
            os.replace = lambda *_: (_ for _ in ()).throw(OSError("simulated replace failure"))
            try:
                cache.factors(15)
            except OSError as error:
                require(str(error) == "simulated replace failure", "wrong atomic failure")
            else:
                raise AssertionError("atomic replacement failure was not raised")
        finally:
            os.replace = replace
        require(path.read_bytes() == before, "failed replacement changed durable cache")

        document = json.loads(path.read_text())
        document["factors"]["8051"][0][1] = True
        document["digest"] = digest(document)
        path.write_text(json.dumps(document, sort_keys=True, separators=(",", ":")) + "\n")
        try:
            DurablePariCache(
                path, generic_sha256="generic", support_sha256="support",
                factor_fallback=factor_fallback,
                classify_fallback=classify_fallback,
                prime_validator=prime_validator,
            )
        except ValueError as error:
            require("bad factor pair" in str(error), "wrong boolean-tamper failure")
        else:
            raise AssertionError("boolean exponent tamper was accepted")

        missing = Path(temporary) / "missing.json"
        try:
            DurablePariCache(
                missing, generic_sha256="generic", support_sha256="support",
                factor_fallback=factor_fallback,
                classify_fallback=classify_fallback,
                prime_validator=prime_validator,
                expected_cache_id=cache_id,
            )
        except FileNotFoundError:
            pass
        else:
            raise AssertionError("missing required cache was silently recreated")
    print("durable PARI cache self-test passed")


if __name__ == "__main__":
    selftest()
