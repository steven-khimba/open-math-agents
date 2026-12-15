#!/usr/bin/env python3
"""Versioned cache binding for the exponent-55 checkpointed search.

This driver deliberately leaves both the hash-pinned generic enumerator and
the existing checkpoint manager unchanged.  ``init`` makes an exact logical
clone of an audited frontier, creates a validated PARI sidecar, and writes an
immutable run descriptor last.  Subsequent actions fail closed unless that
specific cache, checkpoint, driver, and search stack still match.
"""

from argparse import ArgumentParser
from contextlib import ExitStack, contextmanager
from copy import deepcopy
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
import os
from pathlib import Path
import tempfile
from tempfile import TemporaryDirectory

from fcntl import LOCK_EX, LOCK_NB, flock


DIRECTORY = Path(__file__).resolve().parent
DRIVER_PATH = Path(__file__).resolve()
DRIVER_SHA256 = sha256(DRIVER_PATH.read_bytes()).hexdigest()
SCHEMA = "erdos1052-a55-cached-run-v1"
REPLAY_PATH = DIRECTORY / "erdos1052-a55-pari-certified-remaining-replay.py"
REPLAY_SHA256 = sha256(REPLAY_PATH.read_bytes()).hexdigest()


def load_module(name, path):
    specification = spec_from_file_location(name, path)
    if specification is None or specification.loader is None:
        raise RuntimeError(f"cannot load module: {path}")
    module = module_from_spec(specification)
    specification.loader.exec_module(module)
    return module


manager = load_module(
    "erdos1052_a55_checkpoint_manager",
    DIRECTORY / "erdos1052-a55-checkpointed-support-search.py",
)
cache_module = load_module(
    "erdos1052_a55_durable_pari_cache",
    DIRECTORY / "erdos1052-a55-durable-pari-cache.py",
)
SMALL_CERTIFIED_FACTORS = manager.support.SCOPED["SMALL_CERTIFIED_FACTORS"]
ORIGINAL_CANDIDATE_ROWS = manager.support.SCOPED["ORIGINAL_CANDIDATE_ROWS"]
# ``run_path`` returns a mapping that is not necessarily the actual globals
# dictionary retained by the functions it returns.  Patch the latter too.
GENERIC_GLOBALS = ORIGINAL_CANDIDATE_ROWS.__globals__


def require(condition, message):
    if not condition:
        raise ValueError(message)


def document_digest(document):
    payload = {key: value for key, value in document.items() if key != "digest"}
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()
    return sha256(encoded).hexdigest()


def atomic_write_document(path, document):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    document["digest"] = document_digest(document)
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


@contextmanager
def exclusive_path(path):
    lock_path = f"{path}.lock"
    Path(lock_path).parent.mkdir(parents=True, exist_ok=True)
    with open(lock_path, "a+") as stream:
        try:
            flock(stream, LOCK_EX | LOCK_NB)
        except BlockingIOError as error:
            raise RuntimeError(f"cached run is already in use: {path}") from error
        yield


@contextmanager
def exclusive_checkpoints(paths):
    """Lock multiple checkpoint paths in canonical order to avoid deadlock."""
    canonical = sorted({str(Path(path).resolve()) for path in paths})
    with ExitStack() as stack:
        for path in canonical:
            Path(path).parent.mkdir(parents=True, exist_ok=True)
            stack.enter_context(manager.exclusive_checkpoint(path))
        yield


def logical_checkpoint(checkpoint):
    """Remove only transport/version fields, retaining the full frontier ledger."""
    return {
        key: value for key, value in checkpoint.items()
        if key not in {"digest", "manager_sha256"}
    }


def validate_descriptor(document):
    require(document.get("schema") == SCHEMA, "cached-run schema mismatch")
    require(document.get("driver_sha256") == DRIVER_SHA256, "cached-run driver mismatch")
    require(document.get("generic_sha256") == manager.GENERIC_SHA256, "generic mismatch")
    require(document.get("support_sha256") == manager.SUPPORT_SHA256, "support mismatch")
    require(document.get("manager_sha256") == manager.MANAGER_SHA256, "manager mismatch")
    require(document.get("replay_sha256") == REPLAY_SHA256, "PARI replay mismatch")
    require(
        document.get("cache_module_sha256") == cache_module.MODULE_SHA256,
        "cache module mismatch",
    )
    require(document.get("cache_schema") == cache_module.SCHEMA, "cache schema mismatch")
    for key in ("checkpoint_path", "cache_path", "source_checkpoint_path"):
        require(
            isinstance(document.get(key), str) and Path(document[key]).is_absolute(),
            f"{key} must be an absolute path",
        )
    require(
        document["checkpoint_path"] != document["source_checkpoint_path"],
        "migration destination must differ from its source",
    )
    require(isinstance(document.get("cache_id"), str), "cache identity missing")
    require(
        isinstance(document.get("source_checkpoint_digest"), str),
        "source checkpoint digest missing",
    )
    require(
        document.get("digest") == document_digest(document),
        "cached-run descriptor digest mismatch",
    )


def read_descriptor(path):
    with open(path) as stream:
        document = json.load(stream)
    validate_descriptor(document)
    return document


def fresh_prime_validation(values):
    """Re-prove every cached prime; bypass all in-process result caches."""
    for value in values:
        require(type(value) is int and value > 1, "invalid prime candidate")
        if value < 2**64:
            if not manager.support.MODULE["isprime"](value):
                return False
            continue
        process = manager.support.PARI.process
        if process.poll() is not None:
            raise ArithmeticError("PARI process is unavailable for primality revalidation")
        process.stdin.write(f"print(isprime({value}))\n")
        process.stdin.flush()
        answer = process.stdout.readline().strip()
        if answer not in {"0", "1"}:
            raise ArithmeticError(f"unexpected PARI primality result: {answer!r}")
        if answer != "1":
            return False
    return True


def fresh_classify_prime_power(value):
    """Run the complete PARI classifier without its process-local memoisation."""
    require(type(value) is int and value > 1, "invalid prime-power candidate")
    process = manager.support.PARI.process
    if process.poll() is not None:
        raise ArithmeticError("PARI process is unavailable for classification revalidation")
    command = (
        f"n={value};my(root=0,k=0,psp=ispseudoprime(n),pr=0,rpr=0);"
        "if(psp,pr=isprime(n));"
        "if(!pr,k=ispower(n,,&root);if(k,rpr=isprime(root)));"
        "print(psp,\"^\",pr,\"^\",k,\"^\",root,\"^\",rpr)\n"
    )
    process.stdin.write(command)
    process.stdin.flush()
    answer = process.stdout.readline().strip()
    try:
        pseudoprime, prime, exponent, root, root_prime = map(int, answer.split("^"))
    except ValueError as error:
        raise ArithmeticError(f"unexpected PARI classification: {answer!r}") from error
    require(pseudoprime in {0, 1}, "invalid PARI pseudoprime result")
    require(prime in {0, 1}, "invalid PARI primality result")
    require(root_prime in {0, 1}, "invalid PARI root-primality result")
    if prime == 1:
        require(pseudoprime == 1, "PARI prime failed pseudoprime precheck")
        return (value, 1)
    if exponent >= 2 and root_prime == 1:
        require(root > 1 and root**exponent == value, "PARI power does not recompose")
        return (root, exponent)
    return None


def make_cached_factors(cache):
    def cached_factors(value):
        if value < 2**64:
            return SMALL_CERTIFIED_FACTORS(value)
        return cache.factors(value)

    return cached_factors


def make_cached_candidate_rows(cache, original_candidate_rows):
    def candidate_rows(*arguments, **keywords):
        for row, base in original_candidate_rows(*arguments, **keywords):
            if base is not None or row < 2**64:
                yield row, base
                continue
            classification = cache.classify_prime_power(row)
            if classification is not None:
                yield row, classification[0]

    return candidate_rows


def install_cache_callbacks(cache):
    """Cover both direct search calls and helpers retaining generic globals."""
    original_factors = manager.support.MODULE["certified_factors"]
    original_rows = manager.support.MODULE["candidate_rows"]
    cached_factors = make_cached_factors(cache)
    # Do not wrap the replay module's already-filtering candidate callback: it
    # would classify (and discard negatives) through uncached PARI before this
    # layer saw them.  Start from the captured generic generator instead.
    cached_rows = make_cached_candidate_rows(cache, ORIGINAL_CANDIDATE_ROWS)
    manager.ENUMERATE.__globals__["certified_factors"] = cached_factors
    manager.ENUMERATE.__globals__["candidate_rows"] = cached_rows
    # Helper functions such as supplier_congruence retain this original
    # generic-module globals dictionary, so patching only ENUMERATE would leave
    # an uncovered route to expensive factorisation.
    manager.support.MODULE["certified_factors"] = cached_factors
    manager.support.MODULE["candidate_rows"] = cached_rows
    GENERIC_GLOBALS["certified_factors"] = cached_factors
    GENERIC_GLOBALS["candidate_rows"] = cached_rows
    return original_factors, original_rows


def make_cache(path, expected_cache_id=None):
    return cache_module.DurablePariCache(
        path,
        generic_sha256=manager.GENERIC_SHA256,
        support_sha256=manager.SUPPORT_SHA256,
        factor_fallback=manager.support.PARI.factors,
        # Negative cache hits must repeat a real proof, not merely hit the
        # replay module's @cache-decorated in-memory result.
        classify_fallback=fresh_classify_prime_power,
        prime_validator=fresh_prime_validation,
        expected_cache_id=expected_cache_id,
    )


def initialise_run(source_path, descriptor_path, checkpoint_path, cache_path):
    source_path = Path(source_path).resolve()
    descriptor_path = Path(descriptor_path).resolve()
    checkpoint_path = Path(checkpoint_path).resolve()
    cache_path = Path(cache_path).resolve()
    paths = (source_path, descriptor_path, checkpoint_path, cache_path)
    require(len(set(paths)) == len(paths), "run artifact paths must be pairwise distinct")
    for path in (descriptor_path, checkpoint_path, cache_path):
        if path.exists():
            raise FileExistsError(path)
    cache_initialisation_lock = Path(f"{cache_path}.initialise")
    with exclusive_checkpoints((
        source_path, descriptor_path, checkpoint_path, cache_initialisation_lock,
    )):
        # Repeat the preflight while holding all publication locks; otherwise a
        # cooperating initializer could create a destination after the first
        # existence check but before this process acquired the lock.
        for path in (descriptor_path, checkpoint_path, cache_path):
            if path.exists():
                raise FileExistsError(path)
        source_bytes = source_path.read_bytes()
        source = manager.load_checkpoint(source_path)
        clone = deepcopy(source)
        manager.atomic_write(checkpoint_path, clone)
        migrated = manager.load_checkpoint(checkpoint_path)
        require(
            logical_checkpoint(migrated) == logical_checkpoint(source),
            "migrated frontier does not exactly cover the source frontier",
        )
        # Check before publishing any descriptor.  The lock makes this stable
        # for cooperating writers; the byte comparison also detects an actor
        # that ignored the checkpoint lock.
        require(source_path.read_bytes() == source_bytes, "source checkpoint was modified")
        cache = make_cache(cache_path)
        document = {
            "schema": SCHEMA,
            "driver_sha256": DRIVER_SHA256,
            "generic_sha256": manager.GENERIC_SHA256,
            "support_sha256": manager.SUPPORT_SHA256,
            "manager_sha256": manager.MANAGER_SHA256,
            "replay_sha256": REPLAY_SHA256,
            "cache_module_sha256": cache_module.MODULE_SHA256,
            "cache_schema": cache_module.SCHEMA,
            "cache_id": cache.descriptor["cache_id"],
            "checkpoint_path": str(checkpoint_path),
            "cache_path": str(cache_path),
            "source_checkpoint_path": str(source_path),
            "source_checkpoint_digest": sha256(source_bytes).hexdigest(),
        }
        # Descriptor publication is the commit marker and is always last.
        atomic_write_document(descriptor_path, document)
        validate_descriptor(document)
    return document, migrated


def load_bound_run(descriptor_path):
    document = read_descriptor(Path(descriptor_path).resolve())
    checkpoint_path = Path(document["checkpoint_path"])
    cache_path = Path(document["cache_path"])
    if not checkpoint_path.exists():
        raise FileNotFoundError(f"required migrated checkpoint missing: {checkpoint_path}")
    # expected_cache_id makes absence a hard error rather than creating a new
    # empty cache and silently discarding durable work.
    cache = make_cache(cache_path, expected_cache_id=document["cache_id"])
    checkpoint = manager.load_checkpoint(checkpoint_path)
    install_cache_callbacks(cache)
    return document, checkpoint, cache


class FakeCache:
    def __init__(self):
        self.factor_values = []
        self.classified_values = []

    def factors(self, value):
        self.factor_values.append(value)
        return ((value, 1),)

    def classify_prime_power(self, value):
        self.classified_values.append(value)
        return (value, 1)


def selftest(source_path):
    cache_module.selftest()
    with TemporaryDirectory() as temporary:
        root = Path(temporary)
        descriptor_path = root / "run.json"
        checkpoint_path = root / "frontier.json"
        cache_path = root / "pari-cache.json"
        blocked_descriptor = root / "blocked-run.json"
        blocked_checkpoint = root / "blocked-frontier.json"
        blocked_cache = root / "blocked-cache.json"
        with manager.exclusive_checkpoint(Path(source_path).resolve()):
            try:
                initialise_run(
                    source_path, blocked_descriptor, blocked_checkpoint, blocked_cache,
                )
            except RuntimeError as error:
                require("already in use" in str(error), "wrong lock-contention failure")
            else:
                raise AssertionError("source lock contention was ignored")
        require(
            not any(path.exists() for path in (
                blocked_descriptor, blocked_checkpoint, blocked_cache,
            )),
            "lock-contention failure published an artifact",
        )
        document, migrated = initialise_run(
            source_path, descriptor_path, checkpoint_path, cache_path,
        )
        source = manager.load_checkpoint(source_path)
        require(
            logical_checkpoint(migrated) == logical_checkpoint(source),
            "self-test migration lost frontier coverage",
        )
        _, loaded, _ = load_bound_run(descriptor_path)
        require(
            logical_checkpoint(loaded) == logical_checkpoint(source),
            "bound reload lost frontier coverage",
        )

        # A saved factor result survives independently while the frontier stays
        # byte-identical, modelling interruption before the next checkpoint.
        before = checkpoint_path.read_bytes()
        interrupt_cache = cache_module.DurablePariCache(
            root / "interrupt-cache.json",
            generic_sha256="generic", support_sha256="support",
            factor_fallback=lambda value: ((83, 1), (97, 1)),
            classify_fallback=lambda value: None,
            prime_validator=lambda values: tuple(values) == (83, 97),
        )
        require(
            interrupt_cache.factors(8051) == ((83, 1), (97, 1)),
            "interrupt-cache factor save failed",
        )
        require(checkpoint_path.read_bytes() == before, "cache save changed frontier")

        # Callback coverage includes direct factor calls, helper globals, and
        # large candidate classification without invoking a long search.
        fake = FakeCache()
        callback_slots = (
            (manager.ENUMERATE.__globals__, "certified_factors"),
            (manager.ENUMERATE.__globals__, "candidate_rows"),
            (manager.support.MODULE, "certified_factors"),
            (manager.support.MODULE, "candidate_rows"),
            (GENERIC_GLOBALS, "certified_factors"),
            (GENERIC_GLOBALS, "candidate_rows"),
        )
        original_callbacks = [namespace[key] for namespace, key in callback_slots]
        try:
            cached_factors = make_cached_factors(fake)
            large = 2**64 + 13
            require(cached_factors(large) == ((large, 1),), "large factor route missed cache")
            rows = make_cached_candidate_rows(
                fake,
                lambda *args, **kwargs: iter(((large, None), (17, 17), (19, None))),
            )
            require(
                tuple(rows()) == ((large, large), (17, 17), (19, None)),
                "candidate classification route changed traversal",
            )
            install_cache_callbacks(fake)
            installed_factors = manager.ENUMERATE.__globals__["certified_factors"]
            installed_rows = manager.ENUMERATE.__globals__["candidate_rows"]
            require(
                manager.support.MODULE["certified_factors"] is installed_factors
                and GENERIC_GLOBALS["certified_factors"] is installed_factors,
                "direct and retained-helper factor callbacks diverged",
            )
            require(
                manager.support.MODULE["candidate_rows"] is installed_rows
                and GENERIC_GLOBALS["candidate_rows"] is installed_rows,
                "direct and retained-helper candidate callbacks diverged",
            )
            supplier = GENERIC_GLOBALS["supplier_congruence"]
            supplier_function = getattr(supplier, "__wrapped__", supplier)
            require(
                supplier_function.__globals__["certified_factors"] is installed_factors,
                "supplier helper retained an uncovered factor callback",
            )
            require(fake.factor_values == [large], "unexpected factor-cache dispatch")
            require(fake.classified_values == [large], "unexpected classification dispatch")
        finally:
            for (namespace, key), value in zip(callback_slots, original_callbacks):
                namespace[key] = value

        alias = root / "aliased-artifact.json"
        try:
            initialise_run(source_path, alias, alias, root / "unused-cache.json")
        except ValueError as error:
            require("pairwise distinct" in str(error), "wrong path-alias failure")
        else:
            raise AssertionError("aliased run artifacts were accepted")
        require(not alias.exists(), "path-alias rejection wrote an artifact")

        # A descriptor-bound cache may never be silently recreated.
        saved_cache = cache_path.read_bytes()
        cache_path.unlink()
        try:
            try:
                load_bound_run(descriptor_path)
            except FileNotFoundError:
                pass
            else:
                raise AssertionError("missing bound cache was silently recreated")
        finally:
            cache_path.write_bytes(saved_cache)
        require(read_descriptor(descriptor_path) == document, "descriptor reload mismatch")
    print("cached checkpoint driver self-test passed")


def print_status(checkpoint, cache):
    print(json.dumps({
        "case": checkpoint["case"],
        "pending": len(checkpoint["pending"]),
        "completed_tasks": checkpoint["completed_tasks"],
        "solutions": checkpoint["solutions"],
        "enumerator_visits": checkpoint["enumerator_visits"],
        "support_prunes": checkpoint["support_prunes"],
        "cache_id": cache.descriptor["cache_id"],
        "cached_factors": len(cache.document["factors"]),
        "cached_classifications": len(cache.document["classifications"]),
    }, sort_keys=True))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("init", "resume", "refine", "status", "selftest"))
    parser.add_argument("descriptor", nargs="?")
    parser.add_argument("--source")
    parser.add_argument("--checkpoint")
    parser.add_argument("--cache")
    parser.add_argument("--depth", type=int, default=1)
    parser.add_argument("--max-tasks", type=int, default=1)
    parser.add_argument("--memory-mib", type=int, default=2048)
    parser.add_argument("--wall-seconds", type=float, default=None)
    arguments = parser.parse_args()
    try:
        if arguments.action == "selftest":
            source = arguments.source or (
                DIRECTORY / "checkpoints" / "a55-simple5-frontier.json"
            )
            selftest(source)
            return
        if arguments.descriptor is None:
            parser.error("descriptor path is required")
        if arguments.action == "init":
            if not all((arguments.source, arguments.checkpoint, arguments.cache)):
                parser.error("init requires --source, --checkpoint, and --cache")
            document, checkpoint = initialise_run(
                arguments.source, arguments.descriptor,
                arguments.checkpoint, arguments.cache,
            )
            cache = make_cache(document["cache_path"], document["cache_id"])
            print_status(checkpoint, cache)
            return

        with exclusive_path(arguments.descriptor):
            document = read_descriptor(Path(arguments.descriptor).resolve())
            with manager.exclusive_checkpoint(document["checkpoint_path"]):
                document, checkpoint, cache = load_bound_run(arguments.descriptor)
                if arguments.action == "status":
                    print_status(checkpoint, cache)
                    return
                manager.install_memory_guard(arguments.memory_mib)
                if arguments.max_tasks < 1:
                    raise ValueError("--max-tasks must be positive")
                for _ in range(arguments.max_tasks):
                    changed = manager.process_one(
                        checkpoint,
                        refine_extra=arguments.depth if arguments.action == "refine" else None,
                        wall_seconds=arguments.wall_seconds,
                    )
                    if not changed:
                        break
                    manager.atomic_write(document["checkpoint_path"], checkpoint)
            print_status(checkpoint, cache)
    finally:
        manager.support.PARI.close()


if __name__ == "__main__":
    main()
