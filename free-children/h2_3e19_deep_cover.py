"""Generate a tighter path-cover variant without altering the archived solver."""

from pathlib import Path
import subprocess
import sys

DEEP = r"""
// For k<34, the odd part of k is a power of 3: the least allowed
// simple child in the 3^19 family is 17. Stop at 34 unconditionally.
static U first_multiplier(const Z& p, unsigned c, U start) {
    for(U k=start;k<34;k+=2) {
        U odd=k>>__builtin_ctzl(k);
        if(odd!=1 && !(odd==3 && c) && !(odd==9 && c>=2)) continue;
        const Z parent=k*p-1;
        if(std::gcd(mpz_fdiv_ui(parent.get_mpz_t(),wheel),wheel)==1 && possible(parent))
            return k;
    }
    return 34;
}
static U loss(const Z& factor,const Z& p,unsigned c) {
    U k=first_multiplier(p,c,2);
    U num=k+2,den=k;
    if(k<34) {
        U odd=k>>__builtin_ctzl(k);
        U m=first_multiplier(k*p-1,c-(odd==1?0:odd==3?1:2),2);
        // If the actual first multiplier exceeds k, charge the full
        // one-step allowance for k+2. Otherwise use the two-step cost.
        if(m>2) {
            num=k*m+m+2;
            den=k*m;
            if(num*(k+2)<den*(k+4)) {num=k+4;den=k+2;}
        }
    }
    const Z value=ceiling(num*factor,den*(p+1));
    return value>=unit ? unit : value.get_ui();
}
// If 2^h is the first possible Mersenne successor beyond H, the
// sum of the loss allowances over all exponents >=h is 4/2^h.
static U mersenne(const Z& factor,const Z& H) {
    static unsigned skip[513]{};
    unsigned h=mpz_sizeinbase(H.get_mpz_t(),2);
    if(!skip[h]) {
        unsigned i=h;
        while(i<=512 && !possible((Z(1)<<i)-1)) ++i;
        skip[h]=i;
    }
    return ceiling(4*factor,Z(1)<<skip[h]).get_ui();
}
"""


def main():
    directory = Path(sys.argv[1])
    directory.mkdir(exist_ok=True, parents=True)
    src = Path(__file__).with_name("h2_3e19_phase2_path_cover.cpp").read_text()
    src = src[: src.index("static U loss(")] + DEEP + src[src.index("struct Search") :]
    for old, new in [
        ("loss(factor,p)", "loss(factor,p,c-row.charge)"),
        ("(resources+2)*initial", "resources*initial+mersenne(factor,H)"),
    ]:
        assert src.count(old) == 1
        src = src.replace(old, new)
    path = directory / "deep.cpp"
    path.write_text(src)
    flags = subprocess.check_output(
        ["pkg-config", "--cflags", "--libs", "gmpxx"], text=True
    ).split()
    for name, options in [("deep-full", ["-DFULL_BINARY_FOREST"]), ("deep-phase", [])]:
        subprocess.run(
            [
                "c++",
                "-O3",
                "-std=c++17",
                "-Wno-deprecated-literal-operator",
                *options,
                str(path),
                *flags,
                "-o",
                str(directory / name),
            ],
            check=True,
        )


if __name__ == "__main__":
    main()
