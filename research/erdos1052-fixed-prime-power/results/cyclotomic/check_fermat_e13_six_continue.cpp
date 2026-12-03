#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <map>
#include <optional>
#include <sstream>
#include <stdexcept>
#include <string>
#include <tuple>
#include <unordered_map>
#include <utility>
#include <vector>

using U = unsigned long;
using W = __uint128_t;
using Q = mpq_class;

Q TARGET(19683,16384);
std::vector<U> core{5,7,13,17,19,103,617,398581};
std::vector<U> small_multipliers{2,4,6,8,12,16,18};
U mixed_multiplier=22, max_cutoff=1UL<<60;
unsigned max_budget=8;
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
std::vector<Candidate> candidates(const std::vector<U>& active,U lower,unsigned budget,U top) {
    std::vector<Candidate> entries;
    if(lower>top) return entries;
    for(unsigned mask=1;mask<(1U<<active.size());++mask) {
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

struct PendingOption {
    std::vector<U> pending;
    Q before;
    U top;
    unsigned reserved;
};

U floor_cap(const Q& value,U cap) {
    if(value>=cap) return cap;
    if(value<=0) return 0;
    mpz_class as_integer=value.get_num()/value.get_den();
    return as_integer.get_ui();
}

void record(const std::vector<U>& active,unsigned budget,const Q& current) {
    ++unresolved;
    std::cout << "Unresolved row " << row << " fixed";
    for(U p:leaf_tuple) std::cout << ' ' << p;
    std::cout << " open";
    for(U p:active) std::cout << ' ' << p;
    std::cout << " remaining charge " << budget << " gain " << current << std::endl;
}

bool band_upper_below(const std::vector<Candidate>& choices,
                      const std::vector<U>& active,unsigned budget,
                      U lower,U upper,const Q& current) {
    if(choices.size()>16 || active.size()>7 || !upper) return false;
    for(U p:active) {
        if(2*W(p)*lower-1<=upper) return false;
    }
    // A selected first supplier can cover all children in its mask
    // with one path. No two such suppliers can share a child.
    std::array<std::array<std::optional<Q>,14>,128> dp;
    dp[0][0]=Q(1);
    const unsigned size=1U<<active.size();
    for(auto proposal:choices) {
        const Q factor=path(proposal.p);
        for(unsigned mask=0;mask<size;++mask) {
            if(mask&proposal.mask) continue;
            const unsigned united=mask|proposal.mask;
            for(unsigned cost=0;cost+proposal.charge<=budget;++cost) {
                if(!dp[mask][cost]) continue;
                const Q v=*dp[mask][cost]*factor;
                auto& w=dp[united][cost+proposal.charge];
                if(!w || v>*w) w=v;
            }
        }
    }
    const Q tail=path(upper+1);
    std::array<Q,8> tails{};
    for(unsigned k=0;k<=active.size();++k) tails[k]=qpower(tail,k);
    for(unsigned mask=0;mask<size;++mask) {
        const unsigned unassigned=active.size()-__builtin_popcount(mask);
        for(unsigned cost=0;cost<=budget;++cost) {
            if(dp[mask][cost] && current*(*dp[mask][cost])*tails[unassigned]>=low)
                return false;
        }
    }
    return true;
}

void explore(const std::vector<U>& active,const std::vector<std::vector<U>>& pending_lists,
             U last,unsigned budget,const Q& current) {
    ++nodes;
    if(current>=TARGET) return;
    const Q diff=TARGET-current;
    // At a genuine higher-vertex step, the next individual gain
    // cannot carry the whole product to or above R.
    const U lower=std::max(last+1,floor_cap(current/diff,cutoff)+1);

    std::vector<PendingOption> options;
    U top=0;
    for(const auto& pending:pending_lists) {
        unsigned reserved=0;
        for(U p:pending) reserved+=charge(p);
        if(reserved>budget) continue;
        const Q before=current*pending_cap(pending);

        if(pending.empty() && current>=low) {
            // The prefix itself is in the relaxed numerical interval.
            record(active,budget,current);
            continue;
        }

        U upper=pending.empty() ? cutoff : std::min(pending.front(),cutoff);
        if(before<low) {
            // G < R and log(C(x)) <= 2/(x-1).
            upper=floor_cap(1+2*TARGET*Q(active.size())/(low-before),upper);
        }
        // A no-more-vertices-through-cutoff option is not excluded
        // merely by bounding the range of insertions below the cutoff.
        if(upper<lower) {
            if(pending.empty() && upper==cutoff &&
                current*qpower(path(cutoff+1),active.size())>=low)
                record(active,budget,current);
            continue;
        }
        options.push_back({pending,before,upper,reserved});
        top=std::max(top,upper);
    }
    if(options.empty()) return;
    const auto choices=candidates(active,lower,budget,top);
    Q first_product=1;
    std::vector<U> first;
    for(U p:active) {
        W unseen=2*W(p)*lower-1;
        first.push_back(std::max(lower,unseen<top+1 ? U(unseen) : top+1));
    }
    for(auto choice:choices) {
        for(unsigned j=0;j<active.size();++j) if(choice.mask&(1U<<j))
            first[j]=std::min(first[j],choice.p);
    }
    for(U p:first) first_product*=path(p);
    options.erase(std::remove_if(options.begin(),options.end(),
                    [&](auto const& option){return option.before*first_product<low;}),
                  options.end());
    if(options.empty()) return;
    if(options.size()==1 && options[0].pending.empty() &&
        band_upper_below(choices,active,budget,lower,top,current)) return;

    for(auto choice:choices) {
        const Q tails=qpower(path(choice.p),active.size());
        std::vector<std::vector<U>> next_pending;
        for(const auto& option:options) {
            if(choice.charge+option.reserved<=budget && choice.p<=option.top &&
               (option.pending.empty() || choice.p<option.pending.front()) &&
               option.before*tails>=low)
                next_pending.push_back(option.pending);
        }
        if(next_pending.empty()) continue;
        std::vector<U> next;
        for(unsigned j=0;j<active.size();++j) if(!(choice.mask&(1U<<j))) next.push_back(active[j]);
        next.push_back(choice.p);
        explore(next,next_pending,choice.p,budget-choice.charge,current*gain(choice.p));
    }
    std::map<U,std::vector<std::vector<U>>> admitted;
    for(const auto& option:options) if(!option.pending.empty()) {
        const U p=option.pending.front();
        if(p<=option.top && option.before*qpower(path(p),active.size())>=low)
            admitted[p].emplace_back(option.pending.begin()+1,option.pending.end());
    }
    for(const auto& entry:admitted) {
        const U p=entry.first;
        std::vector<U> next=active;
        next.push_back(p);
        leaf_tuple.push_back(p);
        explore(next,entry.second,p,budget-charge(p),current*gain(p));
        leaf_tuple.pop_back();
    }
    for(const auto& option:options)
        if(option.pending.empty() && option.top==cutoff &&
            current*qpower(path(cutoff+1),active.size())>=low)
            record(active,budget,current);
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
    if(argc<6 || argc>11 || argc==10)
        throw std::runtime_error("usage: checkpoint cutoff gap_bits first stop [known-leaf-cap] [ordinary-charge-cap] [13|19 [upper lower]]");
    if(argc>=9) {
        const std::string profile=argv[8];
        if(profile=="19") {
            TARGET=Q(4782969,4194304);
            core={5,7,11,13,23,31,131,389,2851,101917};
            small_multipliers={2,4,6,8,12,16,18,24,32};
            mixed_multiplier=34;
            max_cutoff=1UL<<62;
            max_budget=13;
        } else if(profile!="13") {
            throw std::runtime_error("unknown core profile");
        }
    }
    cutoff=std::stoul(argv[2]);
    unsigned gap=std::stoul(argv[3]);
    U first=std::stoul(argv[4]), stop=std::stoul(argv[5]);
    const U leaf_cap=argc>=7 ? std::stoul(argv[6]) : std::numeric_limits<U>::max();
    const unsigned budget_cap=argc>=8 ? std::stoul(argv[7]) : max_budget;
    if(budget_cap>max_budget) throw std::runtime_error("budget exceeds the core profile");
    if(gap<1 || cutoff<(1UL<<53) || cutoff>=max_cutoff || first>stop)
        throw std::runtime_error("invalid bound");
    mpz_class denominator=mpz_class(1)<<gap;
    low=TARGET-Q(1,denominator);
    if(argc==11) {
        TARGET=Q(argv[9]);
        low=Q(argv[10]);
        TARGET.canonicalize();
        low.canonicalize();
        if(low<=0 || low>=TARGET)
            throw std::runtime_error("invalid rational gain interval");
    }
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
        if(spent>budget_cap) continue;
        std::stringstream choices(line);
        std::string item;
        std::vector<std::vector<U>> pending_lists;
        do {
            std::getline(choices,item,';');
            auto pending=integers(item);
            if(pending.empty() || pending.back()<=leaf_cap)
                pending_lists.push_back(std::move(pending));
        } while(choices.good());
        if(pending_lists.empty()) continue;
        leaf_tuple=leaves;
        explore(active,pending_lists,start_cutoff,budget_cap-spent,current);
    }
    if(row!=stop) throw std::runtime_error("truncated checkpoint file");
    std::cout << "Cutoff " << cutoff << " gap bits " << gap << " rows " << first
              << ' ' << stop << " nodes " << nodes << " unfinished " << unresolved
              << std::endl;
    return unresolved!=0;
}
