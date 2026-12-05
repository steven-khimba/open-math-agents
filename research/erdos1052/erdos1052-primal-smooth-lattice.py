#!/usr/bin/env python3
"""Exact bounded singleton-subtree exclusion via a primal log lattice."""

import argparse
import ast
import json
import shutil
import subprocess
import sys
from fractions import Fraction
from math import isqrt, prod

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)


def primes_through(n):
    flags = bytearray(b"\1") * (n + 1)
    flags[:2] = b"\0\0"
    for p in range(2, isqrt(n) + 1):
        if flags[p]:
            flags[p*p:n+1:p] = b"\0" * ((n-p*p)//p + 1)
    return [p for p in range(2, n+1) if flags[p]]


def log_unit_interval(num, den, scale, terms):
    """Integer interval enclosing scale * log(num / den), for 1 <= num/den <= 2."""
    z_num, z_den = num - den, num + den
    assert 0 <= 3*z_num <= z_den
    lower_power = scale*z_num // z_den
    square_num, square_den = z_num*z_num, z_den*z_den
    lower = 0
    for j in range(terms):
        lower += 2*lower_power // (2*j+1)
        lower_power = lower_power*square_num // square_den
    # Power truncation error < 2; term truncation error < 5 per summand.
    # Since 9^terms > scale, the remaining atanh tail is below one unit.
    assert 9**terms > scale
    return lower, lower + 5*terms + 1


def rounded_log_column(primes, multiplier):
    scale = 2 ** (multiplier.bit_length() + 32)
    terms = (scale.bit_length() + 2)//3
    lo2,hi2 = log_unit_interval(2,1,scale,terms)
    entries = []
    errors = []
    for p in primes:
        shift = p.bit_length()-1
        lo,hi = log_unit_interval(p,2**shift,scale,terms)
        lo += shift*lo2
        hi += shift*hi2
        nearest = (multiplier * (lo + hi) + scale) // (2*scale)
        error_num = max(abs(multiplier*lo-nearest*scale),abs(multiplier*hi-nearest*scale))
        assert error_num <= scale
        entries.append(nearest)
        errors.append(error_num)
    return entries,Fraction(max(errors),scale)


def determinant(a):
    work = [row[:] for row in a]
    n = len(work)
    if n == 0:
        return 1
    sign = 1
    previous = 1
    for k in range(n-1):
        pivot_index = next((i for i in range(k,n) if work[i][k]),None)
        if pivot_index is None:
            return 0
        if k != pivot_index:
            work[k],work[pivot_index] = work[pivot_index],work[k]
            sign=-sign
        pivot=work[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                quotient,remainder=divmod(work[i][j]*pivot-work[i][k]*work[k][j],previous)
                assert remainder==0
                work[i][j]=quotient
        previous=pivot
    return sign*work[-1][-1]


def leading_determinants(a):
    work=[row[:] for row in a]
    n=len(work)
    out=[]
    previous=1
    for k in range(n-1):
        pivot=work[k][k]
        assert pivot>0
        out.append(pivot)
        for i in range(k+1,n):
            for j in range(k+1,n):
                quotient,remainder=divmod(work[i][j]*pivot-work[i][k]*work[k][j],previous)
                assert remainder==0
                work[i][j]=quotient
        previous=pivot
    out.append(work[-1][-1])
    assert out[-1]>0
    return out


def gp_transform(column, gp, timeout):
    dim=len(column)
    data=",".join(map(str,column))
    program=(
        f"d={dim}; b=matid(d); a=[{data}]; B=matconcat([b;a]); "
        "T=qflll(B,1);print(vector(d,i,vector(d,j,T[i,j])));\n"
    )
    result=subprocess.run([gp,"-fq","-s","256m"],input=program,text=True,
                          capture_output=True,check=True,timeout=timeout)
    if not result.stdout.strip():
        raise RuntimeError(result.stderr)
    return ast.literal_eval(result.stdout.strip())


def lower_squared(column, transform):
    assert abs(determinant(transform))==1
    dim=len(column)
    reduced=[]
    for j in range(dim):
        coords=[transform[i][j] for i in range(dim)]
        reduced.append(coords+[sum(a*c for a,c in zip(column,coords))])
    gram=[[sum(a*b for a,b in zip(x,y)) for y in reduced] for x in reduced]
    determinants=leading_determinants(gram)
    return min(Fraction(curr,prev)
               for curr,prev in zip(determinants,[1]+determinants[:-1]))


def certified_size(cap, gap_floor, multiplier, error, bound, mode):
    bit_length = cap.bit_length()

    def valid(size):
        if mode == "singleton":
            budget = size * (bit_length+1) + 2
            height = size * bit_length + 3
            coefficient_squared = budget**2
        else:
            budget = Fraction(5*size, 3)
            coefficient_squared = Fraction(13*size**2, 9)
            height = size if mode == "local-cut" else 1
        length_squared = coefficient_squared + (error*budget + Fraction(
            multiplier*height, gap_floor
        ))**2
        return length_squared < bound

    lo, hi = 0, isqrt(bound.numerator//bound.denominator)+1
    while lo+1 < hi:
        mid = (lo+hi)//2
        if valid(mid):
            lo = mid
        else:
            hi = mid
    return lo


def exact_record(cap, multiplier, transform, claimed_column=None, gap_floor=None):
    primes = primes_through(cap)
    assert primes[-1] == cap and cap % 2 == 1
    floor = 2*cap**(cap*cap) if gap_floor is None else gap_floor
    assert floor > 1
    column, error = rounded_log_column(primes, multiplier)
    if claimed_column is not None:
        assert column == claimed_column
    bound = lower_squared(column, transform)
    modes = ("singleton", "local-cut", "global-cut")
    bounds = {
        mode: certified_size(cap, floor, multiplier, error, bound, mode)
        for mode in modes
    }
    return {"cap":cap,"rank":len(primes),"multiplier":multiplier,"gap_floor":floor,
            "bounds":bounds,"column":column,"transform":transform}


def scan(cap, gp, timeout, shifts, global_scale=False):
    primes = primes_through(cap)
    assert primes[-1] == cap and cap % 2 == 1
    floor = 2*cap**(cap*cap)
    initial_scale = floor
    if global_scale:
        initial_scale <<= (floor.bit_length()-1)//(len(primes)-1)
    best = None
    objective = "global-cut" if global_scale else "singleton"
    for shift in range(shifts):
        m = initial_scale//2**shift
        column, _ = rounded_log_column(primes, m)
        transform = gp_transform(column, gp, timeout)
        record = exact_record(cap, m, transform, column)
        record["shift"] = shift
        if best is None or record["bounds"][objective] > best["bounds"][objective]:
            best = record
    return best


def verify(record):
    cap = record["cap"]
    if "multiplier" in record:
        multiplier = record["multiplier"]
    else:
        multiplier = 2*cap**(cap*cap)//2**record["shift"]
    exact = exact_record(cap, multiplier, record["transform"], record.get("column"), record.get("gap_floor"))
    if "bounds" in record:
        assert exact["bounds"] == record["bounds"]
    if "exponent" in record:
        assert exact["bounds"]["singleton"] == record["exponent"]
    if "global_cut" in record:
        assert exact["bounds"]["global-cut"] == record["global_cut"]
    return exact


def print_record(record):
    bounds = ", ".join(f"{mode}≤{value}" for mode,value in record["bounds"].items())
    print(f"P={record['cap']}, rank={record['rank']}: excluded {bounds}", flush=True)
    dimension = record["rank"]
    height_product = prod(q.bit_length() for q in primes_through(record["cap"]))
    matveev = 2 * 30**(dimension+3) * dimension**5 * height_product
    threshold = record["bounds"]["global-cut"]
    if threshold-1 > 10**11 * matveev * (1+threshold.bit_length()):
        print("  Also excludes all cut costs when g >= a/10^11 at the given gap floor.")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("caps",type=int,nargs="*",default=[7,11,13,17,19,23,29,31])
    parser.add_argument("--timeout",type=float,default=10)
    parser.add_argument("--shifts",type=int,default=4)
    parser.add_argument("--gp",default=shutil.which("gp"))
    parser.add_argument("--certificate")
    parser.add_argument("--verify", help="verify a saved certificate without PARI")
    parser.add_argument("--global-scale", action="store_true")
    options=parser.parse_args()
    if options.verify:
        with open(options.verify) as stream:
            for record in json.load(stream):
                print_record(verify(record))
        return
    all_records=[]
    for cap in options.caps:
        try:
            record=scan(cap,options.gp,options.timeout,options.shifts,options.global_scale)
        except subprocess.TimeoutExpired:
            print(f"P={cap}: LLL proposal timed out",flush=True)
            continue
        all_records.append(record)
        print_record(record)
    if options.certificate:
        with open(options.certificate,"w") as stream:
            json.dump(all_records,stream)
            stream.write("\n")


if __name__=="__main__":
    main()
