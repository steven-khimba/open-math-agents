#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <sstream>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <utility>
#include <vector>

using U = unsigned long;
using W = __uint128_t;
using Q = mpq_class;

Q TARGET(2187,2048);
std::vector<U> core{5,7,11,13,23,31,131,389,2851,101917};
const std::array<U,12> sieve{{2,3,5,7,11,13,17,19,23,29,31,37}};
const std::array<U,7> miller_bases{{2,325,9375,28178,450775,9780504,1795265022}};

Q low;
U cutoff, start_cutoff, nodes=0;
std::unordered_map<U,bool> prime_cache;

Q gain(U p) { return Q(p+1,p); }
Q path(U p) {
    if(p&1) return Q((p+1)/2,(p-1)/2);
    return Q(p+1,p-1);
}
Q qpower(Q a,unsigned n) {
    Q result(1);
    while(n--) result *= a;
    return result;
}
bool in_core(U p) { return std::binary_search(core.begin(),core.end(),p); }
unsigned charge(U p) {
    unsigned result=0;
    for(U value=p+1; value%3==0; value/=3) ++result;
    return result;
}
U power_mod(U a,U e,U m) {
    U v=1;
    while(e) {
        if(e&1) v=W(v)*a%m;
        a=W(a)*a%m;
        e>>=1;
    }
    return v;
}
bool probable_prime(U p) {
    if(p<2) return false;
    for(U d:sieve) {
        if(p%d==0) return p==d;
    }
    U odd=p-1;
    unsigned twos=0;
    while(!(odd&1)) { odd/=2; ++twos; }
    for(U base:miller_bases) {
        if(base%p==0) continue;
        U w=power_mod(base%p,odd,p);
        if(w==1 || w==p-1) continue;
        bool passed=false;
        for(unsigned j=1;j<twos;++j) {
            w=W(w)*w%p;
            if(w==p-1) { passed=true; break; }
        }
        if(!passed) return false;
    }
    return true;
}
bool prime_candidate(U p) {
    auto it=prime_cache.find(p);
    if(it!=prime_cache.end()) return it->second;
    if(prime_cache.size()>=500000) prime_cache.clear();
    return prime_cache.emplace(p,probable_prime(p)).first->second;
}
struct Candidate { U p; unsigned charge, mask; };
std::vector<Candidate> candidates(const std::vector<U>& active,U lower,unsigned budget,U top) {
    std::vector<Candidate> entries;
    if(lower>top) return entries;
    for(unsigned mask=0;mask<(1U<<active.size());++mask) {
        U prod=1;
        for(unsigned j=0;j<active.size();++j) if(mask&(1U<<j)) {
            if(prod>(top+1)/active[j]) { prod=top+2; break; }
            prod*=active[j];
        }
        if(prod>(top+1)/2) continue;
        for(unsigned j=0;j<=budget && prod<=(top+1)/2;++j) {
            U value=2*prod;
            while(value<=lower) value*=2;
            for(;value<=top+1;value*=2) {
                U p=value-1;
                if(!in_core(p) && prime_candidate(p)) entries.push_back({p,j,mask});
                if(value>(top+1)/2) break;
            }
            if(prod>(top+1)/6) break;
            prod*=3;
        }
    }
    std::sort(entries.begin(),entries.end(),[](auto a,auto b){return a.p<b.p;});
    return entries;
}


Q high;
unsigned entry, hidden_charge;
U examined;
U max_nodes;

Q neutral_tail(U first) {
    return Q(3*(first-1),3*(first-1)-8);
}
Q coarse_tail(U first,unsigned count) {
    return qpower(path(first),count)*neutral_tail(first);
}
U bounded_floor(const Q& q, U limit) {
    if(q>=limit) return limit;
    mpz_class answer=q.get_num()/q.get_den();
    return answer.get_ui();
}
bool survives(const std::vector<U>& active,U last,unsigned budget,const Q& gain) {
    ++nodes;
    if(nodes>max_nodes) return true;
    if(gain>=high) return false;
    if(gain>=low) return true;
    if(active.size()>=31) throw std::runtime_error("prefix too wide for mask");
    const unsigned count=active.size()+budget+hidden_charge;
    // The prospective gain is below 2. Each path costs at most 2/(p-1)
    // in log gain and the neutral-leaf geometric tail costs at most 8/(3(p-1)).
    const U top=bounded_floor(1+Q(4*count+6)/(low-gain),cutoff);
    const U lower=std::max(last+1,bounded_floor(gain/(high-gain),cutoff)+1);
    if(top<lower) {
        return top==cutoff && gain*coarse_tail(cutoff+1,count)>=low;
    }
    const auto choices=candidates(active,lower,budget,top);
    if(choices.empty()) return top==cutoff && gain*coarse_tail(cutoff+1,count)>=low;
    Q parent_gain=1;
    std::vector<U> supplier;
    for(U p:active) {
        // A supplier absent from the current subsets would need a new child.
        W unseen=2*W(p)*lower-1;
        supplier.push_back(unseen<top+1 ? U(unseen) : top+1);
    }
    U first_leaf=top+1;
    for(const auto& item:choices) {
        if(item.mask==0) first_leaf=std::min(first_leaf,item.p);
        for(unsigned j=0;j<active.size();++j)
            if(item.mask&(1U<<j)) supplier[j]=std::min(supplier[j],item.p);
    }
    for(U p:supplier) parent_gain*=path(p);
    if(gain*parent_gain*coarse_tail(first_leaf,budget+hidden_charge)<low) return false;
    for(const auto& item:choices) {
        if(gain*coarse_tail(item.p,count)<low) break;
        std::vector<U> next;
        for(unsigned j=0;j<active.size();++j)
            if(!(item.mask&(1U<<j))) next.push_back(active[j]);
        next.push_back(item.p);
        if(survives(next,item.p,budget-item.charge,gain*::gain(item.p))) return true;
    }
    return top==cutoff && gain*coarse_tail(cutoff+1,count)>=low;
}

int main(int argc,char** argv) {
    if(argc<10 || argc>12)
        throw std::runtime_error("usage: prefixes start cutoff hidden-charge cap first stop core packet-charge [exact-lane [lower-gap-bits]]");
    start_cutoff=std::stoul(argv[2]);
    cutoff=std::stoul(argv[3]);
    hidden_charge=std::stoul(argv[4]);
    max_nodes=std::stoul(argv[5]);
    const unsigned first=std::stoul(argv[6]);
    const unsigned stop=std::stoul(argv[7]);
    const std::string profile=argv[8];
    const std::string packet_charge=argv[9];
    if(profile=="11")
        core={7,17,67,83,331,661};
    else if(profile=="13")
        core={5,7,13,17,19,103,617,398581};
    else if(profile=="19t2")
        core={5,7,11,13,17,23,31,131,389,2851,101917};
    else if(profile!="19")
        throw std::runtime_error("unknown core");
    if(packet_charge=="2")
        TARGET=Q(9,8);
    else if(packet_charge=="4")
        TARGET=Q(81,64);
    else if(packet_charge=="6")
        TARGET=Q(729,512);
    else if(packet_charge=="5L")
        TARGET=Q(4131,4096);
    else if(packet_charge!="7")
        throw std::runtime_error("unknown packet charge");
    if(argc>=11) {
        TARGET=Q(argv[10]);
        TARGET.canonicalize();
        if(TARGET<=1 || TARGET>=Q(3,2))
            throw std::runtime_error("invalid exact lane");
    }
    if(start_cutoff<100 || cutoff<=start_cutoff || cutoff>1000000000000UL)
        throw std::runtime_error("invalid prefix cutoffs");
    const unsigned long gap_bits=argc==12 ? std::stoul(argv[11]) : 126;
    if(!gap_bits || gap_bits>126) throw std::runtime_error("invalid lower gap width");
    const mpz_class denomin=mpz_class(1)<<gap_bits;
    low=TARGET-Q(1,denomin);
    high=argc==12 ? TARGET : TARGET+Q(1,denomin);
    std::ifstream input(argv[1]);
    std::string line;
    unsigned kept=0, unknown=0, entries=0;
    while(std::getline(input,line)) {
        std::stringstream rowin(line);
        std::string ratio;
        unsigned budget;
        rowin>>entry>>ratio>>budget;
        if(entry!=entries) throw std::runtime_error("nonconsecutive prefix indices");
        if(entry>=stop) break;
        ++entries;
        if(entry<first) continue;
        std::vector<U> active;
        U p=0;
        while(rowin>>p) active.push_back(p);
        nodes=0;
        const bool yes=survives(active,start_cutoff,budget,Q(ratio));
        examined+=nodes;
        if(yes) {
            ++kept;
            if(nodes>max_nodes) ++unknown;
            std::cout << "Kept " << entry << " nodes " << nodes << std::endl;
        }
    }
    if(entries!=stop) throw std::runtime_error("prefix file did not cover range");
    std::cout << "Range " << first << ' ' << stop << " visited " << examined
              << " kept " << kept << " capped " << unknown << std::endl;
}
