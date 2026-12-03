#include <cstdint>
#include <cstdlib>
#include <iostream>

using u64 = std::uint64_t;
using u128 = unsigned __int128;

u64 binomial_residue(u64 modulus) {
    u64 residue = 1;
    u64 base = 5;
    for (unsigned exponent = 556; exponent != 0; exponent >>= 1) {
        if (exponent & 1) residue = (u128(residue) * base) % modulus;
        base = (u128(base) * base) % modulus;
    }
    return residue;
}

int main(int argc, char **argv) {
    const unsigned bits = (argc == 2) ? std::strtoul(argv[1], nullptr, 10) : 34;
    if (bits < 12 || bits > 40) return 2;
    const u64 cutoff = u64(1) << bits;
    u64 count = 0;
    u64 found = 0;
    for (u64 p = 1113; p < cutoff; p += 1112) {
        ++count;
        if (binomial_residue(p) == p-1) {
            ++found;
            std::cout << "divisor " << p << ", residue mod 3 " << p%3 << '\n';
        }
    }
    std::cout << "cutoff " << cutoff << ", candidates " << count << ", hits " << found << '\n';
}
