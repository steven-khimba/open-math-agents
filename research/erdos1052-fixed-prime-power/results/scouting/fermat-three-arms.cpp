#include <algorithm>
#include <gmpxx.h>
#include <array>
#include <bit>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <unordered_map>
#include <unordered_set>

using U = mpz_class;
using V = std::uint64_t;
constexpr std::array<unsigned,15> wheel{5,7,11,13,17,19,23,29,31,37,41,43,47,53,59};
using Masks = std::array<V,wheel.size()>;
using State = std::array<U,3>;

V hashed(V x) {
    x ^= x >> 30; x *= 0xbf58476d1ce4e5b9ULL;
    x ^= x >> 27; x *= 0x94d049bb133111ebULL;
    return x ^ (x >> 31);
}
struct Hash {
    size_t operator()(const U& x) const {
        V value=0;
        for (size_t i=0; i<mpz_size(x.get_mpz_t()); ++i)
            value=hashed(value ^ mpz_getlimbn(x.get_mpz_t(),i));
        return value;
    }
    size_t operator()(const State& words) const {
        return hashed(operator()(words[0]) ^ (operator()(words[1]) << 1) ^ (operator()(words[2]) << 2));
    }
};

bool prohibited(unsigned mod, bool strong, V sides) {
    return strong || sides % mod == 0 ||
           mod==5 || mod==7 || mod==13 || mod==17 || mod==29 || mod==41 || mod==59;
}

Masks initial(bool strong, V sides) {
    Masks result;
    for (unsigned j = 0; j < wheel.size(); ++j) {
        const unsigned p = wheel[j];
        result[j] = (V{1}<<p) - 2;
        if (prohibited(p,strong,sides)) result[j] &= ~(V{1}<<(p-1));
    }
    return result;
}

// The current prime is (top + prior) / 2^i at a mark in position i.
// Thus its residues 0 and -1 forbid top residues -prior and -word.
Masks extend(const Masks& old, const U& prior, const U& word, bool strong, V sides) {
    Masks result;
    for (unsigned j = 0; j < wheel.size(); ++j) {
        const unsigned p = wheel[j];
        const unsigned prior_residue = mpz_fdiv_ui(prior.get_mpz_t(),p);
        const unsigned nonprime = prior_residue ? p-prior_residue : 0;
        V next = old[j] & ~(V{1}<<nonprime);
        if (prohibited(p,strong,sides)) {
            const unsigned residue = mpz_fdiv_ui(word.get_mpz_t(),p);
            next &= ~(V{1}<<(residue ? p-residue : 0));
        }
        if (!next) return {};
        result[j]=next;
    }
    return result;
}

unsigned bits(const U& x) { return mpz_sizeinbase(x.get_mpz_t(),2); }

// If a nonzero mask contains alternatives, at most one value of that
// coordinate can make coefficient * p * q * r - 1 zero modulo the prime.
bool root_ok(V coefficient, const std::array<const Masks*,3>& masks) {
    for (unsigned j=0; j<wheel.size(); ++j) {
        const unsigned p=wheel[j];
        const V a=(*masks[0])[j], b=(*masks[1])[j], c=(*masks[2])[j];
        if (((a&(a-1))|(b&(b-1))|(c&(c-1))) == 0 &&
            (coefficient*std::countr_zero(a)*std::countr_zero(b)*std::countr_zero(c))%p==1)
            return false;
    }
    return true;
}

int main(int argc, char **argv) {
    const unsigned charge = argc > 1 ? std::strtoul(argv[1],nullptr,10) : 1;
    const bool strong = argc > 2 ? std::strtoul(argv[2],nullptr,10) : true;
    const unsigned limit = argc > 3 ? std::strtoul(argv[3],nullptr,10) : 256;
    const size_t cap = argc > 4 ? std::strtoul(argv[4],nullptr,10) : 2000000;
    const V sides = argc > 5 ? std::strtoul(argv[5],nullptr,10) : 1;
    if (limit > 1024 || charge < 1 || charge > 14 || sides > 3000000 || sides % 2 == 0)
        return 2;
    V m=sides;
    for (unsigned j=0;j<charge;++j) m*=3;
    U modulus=U{1}<<limit;
    U t, denom=static_cast<unsigned long>(m);
    if (!mpz_invert(t.get_mpz_t(),denom.get_mpz_t(),modulus.get_mpz_t())) return 2;
    std::unordered_set<State,Hash> current{{1,1,1}};
    std::unordered_map<U,Masks,Hash> cache{{1,initial(strong,sides)}};
    for (unsigned i=1;i<limit;++i) {
        const U bit=U{1}<<i;
        std::unordered_set<State,Hash> next;
        std::unordered_map<U,Masks,Hash> children;
        std::unordered_map<U,Masks,Hash> live;
        next.reserve(current.size()*2);
        for (const State &words:current) {
            std::array<std::array<const Masks*,2>,3> mptr;
            for (unsigned j=0;j<3;++j) {
                const U w=words[j];
                const auto& base=cache.at(w);
                const U wnext=w+bit;
                mptr[j][0]=&base;
                mptr[j][1]=nullptr;
                if ((i+1-bits(w))%2==0) continue;
                auto it=children.find(wnext);
                if (it==children.end())
                    it=children.emplace(wnext,extend(base,w,wnext,strong,sides)).first;
                if (it->second[0]) mptr[j][1]=&it->second;
            }
            // Each coordinate is odd, so the change in product at the
            // next bit is the parity of the sum of the three chosen bits.
            const U difference=t-words[0]*words[1]*words[2];
            const unsigned parity=mpz_tstbit(difference.get_mpz_t(),i);
            for (unsigned a=0;a<2;++a) for (unsigned b=0;b<2;++b) {
                const unsigned c=a^b^parity;
                const std::array<const Masks*,3> check{mptr[0][a],mptr[1][b],mptr[2][c]};
                if (!check[0] || !check[1] || !check[2]) continue;
                State state{words[0]+a*bit,words[1]+b*bit,words[2]+c*bit};
                std::sort(state.begin(),state.end());
                if (next.contains(state)) continue;
                if (root_ok(2*m,check)) {
                    live.try_emplace(words[0]+a*bit,*check[0]);
                    live.try_emplace(words[1]+b*bit,*check[1]);
                    live.try_emplace(words[2]+c*bit,*check[2]);
                    next.insert(std::move(state));
                }
            }
        }
        current=std::move(next);
        cache=std::move(live);
        if (i%5==4 || current.empty()) std::cout << i+1 << ' ' << current.size() << ' ' << cache.size() << std::endl;
        if (current.empty()) return 0;
        if (current.size()>cap) return 3;
    }
    std::cout << "unresolved " << limit << ' ' << current.size() << std::endl;
    return 1;
}
