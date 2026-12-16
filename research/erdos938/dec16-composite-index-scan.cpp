// clang++ -O3 -std=c++17 erdos938/dec16-composite-index-scan.cpp -o /tmp/e938_index
// Every positive odd index >=3 is included, whether or not its seed is minimal.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using Word = std::uint64_t;
using Wide = unsigned __int128;

Word mod_power(Word base, Word exponent, Word modulus) {
    Word product = 1;
    for (; exponent != 0; exponent >>= 1) {
        if (exponent & 1) product = product * base % modulus;
        base = base * base % modulus;
    }
    return product;
}

Word root_two(Word p) {
    Word odd = p - 1;
    unsigned height = 0;
    while ((odd & 1) == 0) {
        odd >>= 1;
        ++height;
    }
    if (height == 1) return mod_power(2, (p + 1) / 4, p);

    Word nonresidue = 2;
    while (mod_power(nonresidue, (p - 1) / 2, p) != p - 1) ++nonresidue;
    Word root = mod_power(2, (odd + 1) / 2, p);
    Word residue = mod_power(2, odd, p);
    Word generator = mod_power(nonresidue, odd, p);
    while (residue != 1) {
        Word squared = residue * residue % p;
        unsigned order = 1;
        while (squared != 1) {
            squared = squared * squared % p;
            ++order;
        }
        if (order >= height) throw std::runtime_error("invalid Tonelli–Shanks state");
        Word step = mod_power(generator, Word{1} << (height - order - 1), p);
        generator = step * step % p;
        root = root * step % p;
        residue = residue * generator % p;
        height = order;
    }
    return root;
}

std::string decimal(Wide n) {
    std::string result;
    do {
        result.push_back(static_cast<char>('0' + n % 10));
        n /= 10;
    } while (n);
    std::reverse(result.begin(), result.end());
    return result;
}

int main() {
    constexpr Wide upper = Wide{3000000000000ULL} * 1000000000ULL;
    Word seed_limit = 3;
    while (2 * Wide{seed_limit + 2} * (seed_limit + 2) * (seed_limit + 2)
           - 3 * (seed_limit + 2) <= upper) {
        seed_limit += 2;
    }

    std::vector<std::uint8_t> composite(seed_limit + 1);
    std::vector<Word> singleton_product((seed_limit + 1) / 2);
    for (Word seed = 3; seed <= seed_limit; seed += 2) {
        singleton_product[seed / 2] = seed * seed - 2;
    }
    for (Word p = 3; p <= seed_limit; p += 2) {
        if (composite[p]) continue;
        Word square = p * p;
        for (Word multiple = square; multiple <= seed_limit; multiple += 2 * p) {
            composite[multiple] = 1;
        }
        if (p % 8 != 1 && p % 8 != 7) continue;

        Word root = root_two(p);
        Word quotient = (root * root - 2) / p;
        Word inverse = mod_power(2 * root % p, p - 2, p);
        Word lifted = root + p * ((p - quotient % p) * inverse % p);
        if (Wide{lifted} * lifted % square != 2) throw std::runtime_error("invalid lift");
        for (Word start : {lifted, square - lifted}) {
            if (start % 2 == 0) start += square;
            for (Word seed = start; seed <= seed_limit; seed += 2 * square) {
                Word& product = singleton_product[seed / 2];
                if (product % square != 0) throw std::runtime_error("invalid sieve entry");
                do {
                    product /= p;
                } while (product % p == 0);
            }
        }
    }

    std::cout << "seed_limit=" << seed_limit << " x_limit=" << decimal(upper) << '\n';
    for (Word seed = 3; seed <= seed_limit; seed += 2) {
        Word singleton = singleton_product[seed / 2];
        Wide previous = seed;
        Wide x = 2 * Wide{seed} * seed * seed - 3 * seed;
        for (Word index = 3; x <= upper && index <= 256; index += 2) {
            if (index % singleton == 0) {
                std::cout << decimal(x) << ' ' << seed << ' ' << index << '\n';
            }
            Wide next = 2 * (seed * seed - 1) * x - previous;
            previous = x;
            x = next;
        }
        if (x <= upper) throw std::runtime_error("index cap reached");
    }
}
