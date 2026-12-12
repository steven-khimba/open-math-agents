// Unlimited forest replay using a fractional cover of future path starts.
// Same input and counts as h2_3e19_charge_replay.py, no vertex limit.
#include <algorithm>
#include <cstdint>
#include <gmpxx.h>
#include <iostream>
#include <numeric>
#include <vector>

using Z = mpz_class;
using U = unsigned long;
static_assert(sizeof(U)==8);
constexpr U unit = 1UL<<32;
constexpr U wheel = 3UL*5*7*11*13*17*19*23*29*31*37*41*43*47;
struct Row { Z p; U mask; unsigned charge; };
struct Subset { Z product; U mask; };
static Z ceiling(const Z& a, const Z& b) {
    Z c;
    mpz_cdiv_q(c.get_mpz_t(), a.get_mpz_t(), b.get_mpz_t());
    return c;
}
static Z exact(const Z& a, const Z& b) {
    Z c;
    mpz_divexact(c.get_mpz_t(), a.get_mpz_t(), b.get_mpz_t());
    return c;
}
// Exact-key cache. A miss can only cost time. No probable prime is discarded.
static bool possible(const Z& p) {
    if (!mpz_fits_ulong_p(p.get_mpz_t())) return mpz_probab_prime_p(p.get_mpz_t(),12)!=0;
    struct Entry {U key; bool possible;};
    static Entry memo[1<<18]{};
    const U x=p.get_ui();
    auto& e=memo[(x*11400714819323198485UL)>>46];
    if (e.key!=x) e={x,mpz_probab_prime_p(p.get_mpz_t(),12)!=0};
    return e.possible;
}
static U loss(const Z& factor,const Z& p) {
    // The parent of p, if any, is k*p-1 for an even k. The first
    // vertex costs 1/(p+1) and the remaining path at most 2/(k*p)
    // multiplied by p/(p+1). Stop at the first untested k.
    U k=2;
    for (;k<16;k+=2) {
        const Z parent=k*p-1;
        if (std::gcd(mpz_fdiv_ui(parent.get_mpz_t(),wheel),wheel)==1 && possible(parent)) break;
    }
    const Z value=ceiling((k+2)*factor,k*(p+1));
    return value>=unit ? unit : value.get_ui();
}
struct Search {
    Z low_num, low_den, high_num, high_den;
#ifdef FULL_BINARY_FOREST
    unsigned capacity=0;
#else
    static constexpr unsigned capacity=12;
#endif
    std::vector<std::pair<Z,unsigned>> supply;
    U visits=0, open=0;
    bool trace=false;
    void extend(const std::vector<Z>& ep, unsigned c, const Z& a, const Z& b,
                const Z& last) {
        ++visits;
        const Z right=b*low_num;
        const Z deficit=right-a*low_den;
        if (deficit<=0 || ep.size()>60) {++open;return;}
        const Z scaled=a*high_den;
        const Z upper=b*high_num-scaled;
        if (upper<=0) std::abort();
        const Z floor=scaled/upper;
        const Z& after=std::max(last,floor);
        const U resources=ep.size()+c;
        // A path beginning at p costs at most 2/(p+1). The aggregate
        // Mersenne cost is at most 4/(p+1) if p is the least new row.
        const Z factor=ceiling(right*unit,deficit);
        const Z maximum=(factor*(2*resources+4))>>32;
        Z stop=maximum;
        for (const auto& [limit,required]:supply)
            if (capacity-c<required) stop=std::min(stop,limit);
        if (after>=stop) return;
        // H is the successor horizon. Starts above it get a baseline
        // payment per input plus a geometric Mersenne allowance.
        const Z H=maximum*4;
        if (mpz_sizeinbase(H.get_mpz_t(),2)>512) {++open;return;}
        std::vector<Row> rows;
        if (mpz_fits_ulong_p(H.get_mpz_t())) {
            // Use one extra word for every product and shift, and
            // narrow only after comparison with the single-word horizon.
            using Wide=unsigned __int128;
            const U horizon=H.get_ui(), half=horizon/2, least=after.get_ui()+2;
            std::vector<std::pair<U,U>> sets{{1,0}};
            for (unsigned i=0;i<ep.size();++i) {
                if (ep[i]>half) continue;
                U v=ep[i].get_ui();
                const auto n=sets.size();
                for (std::size_t j=0;j<n;++j) {
                    Wide product=Wide(sets[j].first)*v;
                    if (product<=half) sets.emplace_back(U(product),sets[j].second|(1UL<<i));
                }
            }
            constexpr U modulus=3*5*7*11*13;
            static const auto allowed=[]() {
                std::vector<unsigned char> table(modulus);
                for (U i=0;i<modulus;++i) table[i]=std::gcd(i,modulus)==1;
                return table;
            }();
            for (auto [base,mask]:sets) {
                Wide d=base;
                for (unsigned j=0;j<=c && d<=half;++j,d*=3) {
                    int shift=__builtin_clzl(U(d))-__builtin_clzl(least);
                    Wide x=d<<std::max(1,shift);
                    if (x<least) x<<=1;
                    for (;x<=horizon;x<<=1) {
                        U p=U(x)-1;
                        if (!allowed[p%modulus] || !(p%17) || !(p%19) || !(p%23) ||
                            !(p%29) || !(p%31) || !(p%37) || !(p%41) || !(p%43) ||
                            !(p%47) || p==101917) continue;
                        Z value=p;
                        if (possible(value)) rows.push_back({std::move(value),mask,j});
                    }
                }
            }
        } else {
            const Z half=H>>1;
            std::vector<Subset> subsets{{1,0}};
            for (unsigned i=0;i<ep.size();++i) {
                const auto count=subsets.size();
                for (std::size_t j=0;j<count;++j) {
                    Z x=ep[i]*subsets[j].product;
                    if (x<=half) subsets.push_back({std::move(x),subsets[j].mask|(1UL<<i)});
                }
            }
            const Z least=after+2;
            const auto bits=mpz_sizeinbase(least.get_mpz_t(),2);
            for (const auto& subset:subsets) {
                Z d=subset.product;
                for (unsigned j=0;j<=c && d<=half;++j,d*=3) {
                    const auto db=mpz_sizeinbase(d.get_mpz_t(),2);
                    Z x=d<<(bits>db?bits-db:1);
                    if (x<least) x<<=1;
                    for (;x<=H;x<<=1) {
                        const U rem=mpz_fdiv_ui(x.get_mpz_t(),wheel);
                        if (std::gcd((rem+wheel)-1,wheel)!=1 || x==101918) continue;
                        rows.push_back({x-1,subset.mask,j});
                    }
                }
            }
        }
        std::sort(rows.begin(),rows.end(),[](const Row& x,const Row& y){return x.p>y.p;});
        const U initial=ceiling(2*factor,H).get_ui();
        std::vector<U> price(ep.size()+1,initial);
        U total=(resources+2)*initial;
        for (const auto& row:rows) {
            const auto& p=row.p;
            if (!mpz_fits_ulong_p(H.get_mpz_t()) && !possible(p)) continue;
            if (total<unit) {
                // Prices are shared by all starts in the suffix p' >= p.
                // Only raise prices, so previously covered rows stay covered.
                U demand=loss(factor,p);
                if (!row.mask && !row.charge) total+=demand;
                else {
                    U paid=price.back()*row.charge;
                    for (U m=row.mask;m;m&=m-1) paid+=price[__builtin_ctzl(m)];
                    if (paid<demand) {
                        U count=__builtin_popcountl(row.mask)+row.charge;
                        U add=(demand-paid+count-1)/count;
                        for (U m=row.mask;m;m&=m-1) price[__builtin_ctzl(m)]+=add;
                        if (row.charge) price.back()+=add;
                        total+=add*(__builtin_popcountl(row.mask)+(row.charge?c:0));
                    }
                }
            }
            if (total<unit || p>stop) continue;
            std::vector<Z> next;
            Z d=1;
            for (unsigned i=0;i<ep.size();++i) {
                if (row.mask&(1UL<<i)) d*=ep[i];
                else next.push_back(ep[i]);
            }
            next.push_back(p);
            extend(next,c-row.charge,a*exact(p+1,d),exact(b,d)*p,p);
        }
    }
};
int main(int argc,char** argv) {
    Search search;
    Z horizon,refine;
    unsigned tight,cap,n,progress,count;
    if (argc>2 || (argc==2 && std::string(argv[1])!="--trace")) return 2;
    search.trace=argc==2;
    if (!(std::cin>>horizon>>refine>>search.low_num>>search.low_den>>search.high_num
          >>search.high_den>>tight>>cap>>n>>progress>>count)) return 2;
#ifdef FULL_BINARY_FOREST
    if (cap<2 || cap>14 || search.high_num!=4782969 || search.high_den!=4194304) return 2;
    search.capacity=cap;
#else
    if (cap!=12 || search.high_num!=9034497 || search.high_den!=8388608) return 2;
#endif
    search.supply.resize(n);
    for(auto& [limit,required]:search.supply)
        if (!(std::cin>>limit>>required)) return 2;
    for(unsigned i=0;i<count;++i) {
        unsigned c,size;
        Z a,b;
        if (!(std::cin>>c>>a>>b>>size) || c>search.capacity) return 2;
        std::vector<Z> ep(size);
        Z product=1;
        for(auto& p:ep) {if (!(std::cin>>p)) return 2; product*=p;}
        if (product!=b) return 2;
        const U old=search.visits;
        search.extend(ep,c,a,b,4095);
        if (search.trace) std::cerr<<i<<" "<<search.visits-old<<" "<<search.open<<std::endl;
    }
    std::cout<<search.visits<<" "<<search.open<<" 0\n";
}
