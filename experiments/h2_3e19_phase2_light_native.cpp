// Exhaust small seed trees. A probable prime is always kept.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <vector>
#include <gmp.h>

using U = unsigned long;
static_assert(sizeof(U) == 8);
using V = std::vector<U>;
constexpr U limit = U(1) << 63;
using Key = std::pair<V, unsigned>;
std::map<Key,V> trees;
V indices;
bool possible_prime(U p) {
    constexpr U wheel = 3UL*5*7*11*13*17*19*23*29*31*37*41*43*47;
    if (std::gcd(p, wheel) != 1) return false;
    mpz_t n;
    mpz_init_set_ui(n,p);
    bool ok = mpz_probab_prime_p(n, 12) != 0;
    mpz_clear(n);
    return ok;
}
const V& tree(const V& inputs, unsigned size);
void forest(const V& inputs, unsigned count, U bound, V& out) {
    if (!count) {
        U d=1;
        for (auto p : inputs) {
            if (d > bound/p) return;
            d *= p;
        }
        out.push_back(d);
        return;
    }
    if (bound < 4096) return;
    for (unsigned mask=0; mask < (1u << inputs.size()); ++mask) {
        V left, right;
        bool skip=false;
        for (unsigned i=0; i<inputs.size(); ++i) {
            // Equal inputs selected for the first tree form an initial segment.
            if (i && inputs[i]==inputs[i-1] && ((mask>>(i-1))&3)==2) {skip=true; break;}
            ((mask>>i)&1 ? left : right).push_back(inputs[i]);
        }
        if (skip) continue;
        for (unsigned k=1; k<=count; ++k) {
            const V& primes=tree(left,k);
            if (primes.empty() || primes.front()>bound) continue;
            V rest;
            forest(right,count-k,bound/primes.front(),rest);
            for (auto d : rest) {
                U cap=bound/d;
                for (auto p : primes) {
                    if (p>cap) break;
                    out.push_back(d*p);
                }
            }
        }
    }
}
void unique_values(V& v) {
    std::sort(v.begin(),v.end());
    v.erase(std::unique(v.begin(),v.end()),v.end());
}
const V& tree(const V& inputs, unsigned size) {
    auto [it,fresh]=trees.try_emplace({inputs,size});
    auto& values=it->second;
    if (fresh) {
        V products;
        forest(inputs,size-1,limit,products);
        unique_values(products);
        for (auto d : products) {
            while (d<=limit) {
                U p=d+(d-1); // 2d-1, including d=2^63
                if (p>4095 && p!=101917 && possible_prime(p)) values.push_back(p);
                d<<=1;
                if (!d) break;
            }
        }
        unique_values(values);
    }
    return values;
}
int main() {
    unsigned n;
    if (!(std::cin>>n) || !n) return 2;
    indices.resize(n);
    for (auto& i:indices) if (!(std::cin>>i)) return 2;
    unsigned size, groups;
    while (std::cin>>size>>groups) {
        U tested=0, hits=0;
        for (unsigned g=0; g<groups; ++g) {
            unsigned len;
            if (!(std::cin>>len) || len+size>7 || !size) return 2;
            V inputs(len);
            for (auto& p:inputs) if (!(std::cin>>p) || p<3) return 2;
            V products;
            forest(inputs,size,limit,products);
            unique_values(products);
            for (auto d:products) {
                if (d%8!=1) continue;
                U q=d+(d-1);
                if (!possible_prime(q)) continue;
                ++tested;
                for (auto ell:indices) {
                    if ((q-1)%(16*ell)) continue;
                    mpz_t base,mod,res;
                    mpz_inits(base,mod,res,nullptr);
                    mpz_set_ui(base,16);
                    mpz_set_ui(mod,q);
                    mpz_powm_ui(res,base,ell,mod);
                    if (mpz_cmp_ui(res,q-1)==0) {
                        ++hits;
                        std::cout<<"hit "<<ell<<" "<<q<<" "<<size;
                        for(auto p:inputs) std::cout<<" "<<p;
                        std::cout<<std::endl;
                    }
                    mpz_clears(base,mod,res,nullptr);
                }
            }
        }
        std::cout<<size<<" "<<groups<<" "<<tested<<" "<<hits<<std::endl;
    }
    return std::cin.eof()?0:2;
}
