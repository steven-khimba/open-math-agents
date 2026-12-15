#!/usr/bin/env python3
"""Exact bounded runner transcribed from the one representative factor run.

This source was preserved immediately after the interactive run.  It is not
executed by the certificate replay.  Running it again requires ``--run`` and
would be a new diagnostic, not a replay of the recorded elapsed observations.
"""

import json
import subprocess
import sys
import time


EXPECTED_GP_VERSION = "GP/PARI CALCULATOR Version 2.19.1 (released)"
TIMEOUT_SECONDS = 5.0
DATASIZE_MIB = 384
GP_STACK_MIB = 256
CASES = (
    ((227, 54, 54),
     6560408142273905829843138762273629430012651257743328993564701643336276603157129198793),
    ((41275621, 17, 17),
     70973765292511547381660588721705906159681218075420436936295303939063791020512183426524350168421290055944279379122467990561),
    ((39170694337062518001758950746875173, 6, 6),
     65067558841484004752465680317332317090843315331366086205141032385397521002018590774748577198541029148351271979072663562616287765681973),
    ((25391, 40, 40),
     890745783726815912595318438687370258438341423288384867030092354188068461989071937462926680776298480297244366977731795465580802161330407261441),
    ((2971, 46, 46),
     642268511175122220036373477982149556377187268680475601418695087550149975160597228364932540630188177873857393143180622242010125202406181997828331639752841),
)


def gp_program(value):
    return (
        f"n={value};f=factor(n);print(\"ROWS \",matsize(f)[1]);"
        "for(i=1,matsize(f)[1],print(f[i,1],\" \",f[i,2]));"
        "print(\"DONE\")\n"
    )


def command():
    return [
        "zsh", "-c",
        f"limit datasize {DATASIZE_MIB}m; "
        f"exec gp -q -f -s {GP_STACK_MIB}M",
    ]


def run_case(key, value):
    started = time.monotonic()
    try:
        process = subprocess.run(
            command(), input=gp_program(value), text=True,
            capture_output=True, timeout=TIMEOUT_SECONDS, check=False,
        )
        elapsed = time.monotonic() - started
        complete = process.returncode == 0 \
            and process.stdout.rstrip().endswith("DONE")
        return {
            "key": key, "bits": value.bit_length(),
            "status": "complete" if complete else "error",
            "elapsed_seconds": round(elapsed, 4),
            "returncode": process.returncode,
            "timeout_exception": False,
            "stdout": process.stdout.strip(), "stderr": process.stderr.strip(),
        }
    except subprocess.TimeoutExpired as error:
        elapsed = time.monotonic() - started
        stdout = error.stdout.decode() if isinstance(error.stdout, bytes) \
            else (error.stdout or "")
        stderr = error.stderr.decode() if isinstance(error.stderr, bytes) \
            else (error.stderr or "")
        return {
            "key": key, "bits": value.bit_length(), "status": "timeout",
            "elapsed_seconds": round(elapsed, 4), "returncode": None,
            "timeout_exception": True,
            "stdout": stdout.strip(), "stderr": stderr.strip(),
        }


def main():
    if sys.argv[1:] != ["--run"]:
        raise SystemExit(
            "refusing a second factor diagnostic; pass --run only with new authorisation"
        )
    version = subprocess.run(
        ["gp", "--version"], text=True, capture_output=True,
        timeout=2.0, check=False,
    )
    combined = version.stdout + version.stderr
    if EXPECTED_GP_VERSION not in combined:
        raise RuntimeError("unexpected PARI/GP version")
    results = []
    for key, value in CASES:
        result = run_case(key, value)
        results.append(result)
        print(json.dumps(result, sort_keys=True), flush=True)
    print("SUMMARY", json.dumps({
        "complete": sum(item["status"] == "complete" for item in results),
        "timeout": sum(item["status"] == "timeout" for item in results),
        "error": sum(item["status"] == "error" for item in results),
    }, sort_keys=True))


if __name__ == "__main__":
    main()
