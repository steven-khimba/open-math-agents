#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <map>
#include <sstream>
#include <string>
#include <tuple>
#include <unordered_map>
#include <vector>

using U = unsigned long;
using W = __uint128_t;
using Q = mpq_class;

Q TARGET(19683,16384);
std::vector<U> core{5,7,13,17,19,103,617,398581};
std::vector<U> small_multipliers{2,4,6,8,12,16,18};
U mixed_multiplier=22, leaf_limit=1UL<<53;
unsigned charge_cap=8, min_bits=52;
const std::array<U,12> sieve{{2,3,5,7,11,13,17,19,23,29,31,37}};
const std::array<U,7> miller_bases{{2,325,9375,28178,450775,9780504,1795265022}};

Q low;
U cutoff, start_cutoff, nodes=0, unresolved=0, row=0;
std::vector<U> leaf_tuple;
std::unordered_map<U,bool> prime_cache;
std::array<std::unordered_map<U,Q>,4> cap_cache;
std::map<std::vector<U>,Q> pending_cache;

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
Q leaf_cap(U p,unsigned levels) {
    if(!levels || p>std::numeric_limits<U>::max()/mixed_multiplier) return path(p);
    auto& cache=cap_cache[levels];
    auto it=cache.find(p);
    if(it!=cache.end()) return it->second;
    Q best=path(mixed_multiplier*p-1);
    for(U a:small_multipliers) {
        const U q=a*p-1;
        if(!in_core(q) && prime_candidate(q)) {
            const Q option=leaf_cap(q,levels-1);
            if(option>best) best=option;
        }
    }
    best*=gain(p);
    return cache.emplace(p,best).first->second;
}
Q pending_cap(const std::vector<U>& pending) {
    auto it=pending_cache.find(pending);
    if(it!=pending_cache.end()) return it->second;
    Q result(1);
    for(U p:pending) result*=leaf_cap(p,3);
    return pending_cache.emplace(pending,result).first->second;
}
struct Candidate { U p; unsigned charge, mask; };
std::vector<Candidate> candidates(const std::vector<U>& active,U last,unsigned budget,U top) {
    std::vector<Candidate> entries;
    for(unsigned mask=1;mask<(1U<<active.size());++mask) {
        U prod=1;
        for(unsigned j=0;j<active.size();++j) if(mask&(1U<<j)) {
            if(prod>(top+1)/active[j]) { prod=top+2; break; }
            prod*=active[j];
        }
        if(prod>(top+1)/2) continue;
        for(unsigned j=0;j<=budget && prod<=(top+1)/2;++j) {
            for(U value=2*prod;value<=top+1;value*=2) {
                U p=value-1;
                if(p>last && !in_core(p) && prime_candidate(p)) entries.push_back({p,j,mask});
                if(value>(top+1)/2) break;
            }
            if(prod>(top+1)/6) break;
            prod*=3;
        }
    }
    std::sort(entries.begin(),entries.end(),[](auto a,auto b){return a.p<b.p;});
    return entries;
}
void explore(const std::vector<U>& active,const std::vector<U>& pending,U last,unsigned budget,const Q& current) {
    ++nodes;
    if(current>=TARGET) return;
    unsigned reserved=0;
    for(U p:pending) reserved+=charge(p);
    if(reserved>budget) return;
    Q future_leaves=pending_cap(pending);
    Q before=current*future_leaves;
    U top=pending.empty() ? cutoff : std::min(pending.front(),cutoff);
    if(before<low) {
        Q limit=1+Q(4*active.size())/(low-before);
        if(limit<top) {
            mpz_class as_integer=limit.get_num()/limit.get_den();
            top=as_integer.get_ui();
        }
    }
    if(top<=last) return;
    const auto choices=candidates(active,last,budget,top);
    Q upper=before;
    std::vector<U> first;
    for(U p:active) {
        W unseen=2*W(p)*(last+1+last%2)-1;
        first.push_back(unseen<top+1 ? U(unseen) : top+1);
    }
    for(auto choice:choices) {
        for(unsigned j=0;j<active.size();++j) if(choice.mask&(1U<<j)) {
            first[j]=std::min(first[j],choice.p);
        }
    }
    for(U p:first) upper*=path(p);
    if(upper<low) return;
    for(auto choice:choices) {
        if(!pending.empty() && choice.p>=pending.front()) break;
        if(before*qpower(path(choice.p),active.size())<low) break;
        std::vector<U> next;
        for(unsigned j=0;j<active.size();++j) if(!(choice.mask&(1U<<j))) next.push_back(active[j]);
        next.push_back(choice.p);
        explore(next,pending,choice.p,budget-choice.charge,current*gain(choice.p));
    }
    if(!pending.empty()) {
        U p=pending.front();
        if(p<=top && before*qpower(path(p),active.size())>=low) {
            std::vector<U> next=active;
            next.push_back(p);
            std::vector<U> remainder(pending.begin()+1,pending.end());
            explore(next,remainder,p,budget-charge(p),current*gain(p));
        }
    } else if(current*qpower(path(cutoff+1),active.size())>=low) {
        ++unresolved;
        std::cout << "Unresolved row " << row << " leaves";
        for(U p:leaf_tuple) std::cout << ' ' << p;
        std::cout << " open";
        for(U p:active) std::cout << ' ' << p;
        std::cout << " remaining charge " << budget << " gain " << current << std::endl;
    }
}
std::vector<U> integers(std::string text) {
    std::replace(text.begin(),text.end(),',',' ');
    std::stringstream input(text);
    std::vector<U> values;
    U value;
    while(input>>value) values.push_back(value);
    return values;
}
std::string cut(std::string& line,const std::string& token) {
    std::size_t end=line.find(token);
    if(end==std::string::npos) throw std::runtime_error("unrecognized checkpoint row");
    std::string start=line.substr(0,end);
    line.erase(0,end+token.size());
    return start;
}
int main(int argc,char** argv) {
    if(argc!=6 && argc!=7)
        throw std::runtime_error("usage: checkpoint cutoff gap_bits first stop [13|19]");
    if(argc==7) {
        const std::string profile=argv[6];
        if(profile=="19") {
            TARGET=Q(4782969,4194304);
            core={5,7,11,13,23,31,131,389,2851,101917};
            small_multipliers={2,4,6,8,12,16,18,24,32};
            mixed_multiplier=34;
            leaf_limit=1UL<<47;
            charge_cap=13;
            min_bits=60;
        } else if(profile!="13") {
            throw std::runtime_error("unknown core profile");
        }
    }
    cutoff=std::stoul(argv[2]);
    unsigned gap=std::stoul(argv[3]);
    U first=std::stoul(argv[4]), stop=std::stoul(argv[5]);
    if(gap<min_bits || cutoff<leaf_limit || cutoff>=(1UL<<60) || first>stop)
        throw std::runtime_error("invalid bound");
    mpz_class denominator=mpz_class(1)<<gap;
    low=TARGET-Q(1,denominator);
    std::ifstream input(argv[1]);
    if(!input) throw std::runtime_error("cannot open checkpoint");
    std::string line,label;
    std::getline(input,line);
    std::stringstream header(line);
    header>>label>>start_cutoff;
    std::getline(input,line);
    std::getline(input,line);
    std::getline(input,line);
    std::stringstream count_line(line);
    U count;
    count_line>>label>>label>>count;
    if(stop>count || start_cutoff>=cutoff) throw std::runtime_error("checkpoint range exceeds file");
    std::cout << "Start cutoff " << start_cutoff << " checkpoints " << count
              << " rows " << first << ' ' << stop << std::endl;
    for(row=0; row<stop && std::getline(input,line); ++row) {
        if(row<first) continue;
        if((row-first)%1000==0) std::cout<<"Checkpoint "<<row<<" nodes "<<nodes<<" unfinished "<<unresolved<<std::endl;
        const auto active=integers(cut(line," leaves "));
        const auto leaves=integers(cut(line," charge "));
        const unsigned spent=std::stoul(cut(line," gain "));
        const Q current(cut(line," pending"));
        std::stringstream choices(line);
        std::string item;
        do {
            std::getline(choices,item,';');
            const auto pending=integers(item);
            leaf_tuple=leaves;
            leaf_tuple.insert(leaf_tuple.end(),pending.begin(),pending.end());
            explore(active,pending,start_cutoff,charge_cap-spent,current);
        } while(choices.good());
    }
    if(row!=stop) throw std::runtime_error("truncated checkpoint file");
    std::cout << "Cutoff " << cutoff << " gap bits " << gap << " rows " << first
              << ' ' << stop << " nodes " << nodes << " unfinished " << unresolved
              << std::endl;
    return unresolved!=0;
}
