// Check triples of admissible words with ABC = -1 mod 2^236.
// Every survivor must have all three words equal to -1 mod 2^225.
// Adapted from the unlabelled search in check_four_three.cpp.
#include <boost/multiprecision/cpp_int.hpp>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>

using U = boost::multiprecision::uint512_t;
using W = std::uint64_t;
constexpr int precision = 236;
constexpr std::array primes{3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61};
constexpr int N = primes.size();
struct Arm {
    U word;
    W available[N];
    int residue[N];
};
int powers[precision][N];
W states[precision+1], labelled[precision+1];

bool append(const Arm& a, int j, Arm& b) {
    for (int i=0; i<N; ++i) {
        W mask = a.available[i] & ~(W(1) << a.residue[i]);
        if (!mask) return false;
        b.available[i] = mask;
        b.residue[i] = (a.residue[i]+powers[j][i]) % primes[i];
    }
    b.word=a.word;
    bit_set(b.word,j);
    return true;
}

void search(const Arm& a, const Arm& b, const Arm& c, int j) {
    // Words are ordered lexicographically from the least significant bit.
    bool ab = a.word==b.word, bc = b.word==c.word;
    ++states[j];
    labelled[j] += ab && bc ? 1 : (ab || bc ? 3 : 6);
    if (j==precision) {
        const U mask=(U(1)<<225)-1;
        if ((a.word&b.word&c.word&mask)!=mask) std::abort();
        return;
    }
    Arm x,y,z;
    bool A=append(a,j,x), B=append(b,j,y), C=append(c,j,z);
    bool parity=bit_test(U(a.word*b.word*c.word+1),j);
    // New bits must have this parity. On equal prefixes keep bits in
    // nondecreasing order. Every orbit under permutations is retained.
    if (!parity) {
        search(a,b,c,j+1);
        if (A && B && !bc) search(x,y,c,j+1);
        if (A && C && !ab) search(x,b,z,j+1);
        if (B && C) search(a,y,z,j+1);
    } else {
        if (A && !ab) search(x,b,c,j+1);
        if (B && !bc) search(a,y,c,j+1);
        if (C) search(a,b,z,j+1);
        if (A && B && C) search(x,y,z,j+1);
    }
}

int main() {
    Arm a;
    a.word=3;
    for (int i=0; i<N; ++i) {
        a.available[i]=(W(1)<<primes[i])-4; // The first markers exclude 0,1.
        a.residue[i]=3%primes[i];
        powers[0][i]=1;
        for (int j=1; j<precision; ++j)
            powers[j][i]=2*powers[j-1][i]%primes[i];
    }
    search(a,a,a,2);
    W total=0, ordered=0;
    for (int j=2; j<=precision; ++j) {
        total+=states[j];
        ordered+=labelled[j];
        std::printf("%d %llu %llu\n",j,(unsigned long long)states[j],
                    (unsigned long long)labelled[j]);
    }
    std::printf("total %llu %llu\n",(unsigned long long)total,(unsigned long long)ordered);
    return states[precision]==43 && labelled[precision]==229 ? EXIT_SUCCESS : EXIT_FAILURE;
}
