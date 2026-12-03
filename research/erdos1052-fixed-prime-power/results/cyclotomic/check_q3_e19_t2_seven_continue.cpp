#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <map>
#include <set>
#include <sstream>
#include <stdexcept>
#include <unordered_map>
#include <vector>
using Z=mpz_class;
using R=mpq_class;
constexpr unsigned max_leaves=9;
constexpr unsigned max_masks=1U<<max_leaves;
struct Leaf {Z p; unsigned charge; R cap;};
struct Move {Z p; unsigned charge; unsigned mask;};
const R target(9034497,8388608);
R lane=target;
R low=lane-R(1,Z(1)<<126);
const std::set<Z> core{5,7,11,13,17,23,31,131,389,2851,101917};
std::set<Z> forbidden;
std::unordered_map<unsigned long,bool> small_primes;
std::map<Z,bool> primes;
std::vector<Leaf> options;
uint64_t nodes=0,max_nodes;
bool list_first_moves=false, slice_first_moves=false;
Z first_move_lower,first_move_upper;
bool list_second_moves=false, slice_second_moves=false;
Z forced_first_move,second_move_lower,second_move_upper;
bool list_prefix_moves=false, slice_prefix_moves=false;
std::vector<Z> fixed_prefix_moves;

R ratio(const Z& numer,const Z& denom) {
    R value(numer,denom);
    value.canonicalize();
    return value;
}
Z floor(const R& value) {
    return value.get_num()/value.get_den();
}
unsigned charge(Z shift) {
    unsigned n=0;
    while(mpz_divisible_ui_p(shift.get_mpz_t(),3)) {shift/=3; ++n;}
    return n;
}
bool could_prime(const Z& p) {
    if(mpz_fits_ulong_p(p.get_mpz_t())) {
        const unsigned long label=p.get_ui();
        const auto found=small_primes.find(label);
        if(found!=small_primes.end())return found->second;
        const bool result=mpz_probab_prime_p(p.get_mpz_t(),12)!=0;
        if(small_primes.size()<300000)small_primes.emplace(label,result);
        return result;
    }
    auto found=primes.find(p);
    if(found!=primes.end())return found->second;
    bool result=mpz_probab_prime_p(p.get_mpz_t(),12)!=0;
    if(primes.size()<300000)primes[p]=result;
    return result;
}
#ifdef RESIDUE_PARENT_BOUND
R residue_path_cap(const Z& p,unsigned depth) {
    std::array<unsigned,5> numerators{2,2,13,5,29};
    std::array<unsigned,5> denominators{1,1,8,4,16};
    const unsigned residue=mpz_fdiv_ui(p.get_mpz_t(),5);
    const bool charged=mpz_fdiv_ui(p.get_mpz_t(),3)==2;
    const R cap=charged ? 1+ratio(3,2*(p-1))
                         : 1+ratio(numerators[residue],denominators[residue]*(p-1));
    if(depth==0 || p>1000000)return cap;
    static std::array<std::unordered_map<unsigned long,R>,3> cache;
    auto& lookup=cache[depth];
    const unsigned long label=p.get_ui();
    auto known=lookup.find(label);
    if(known!=lookup.end())return known->second;
    R best=1+ratio(2,94*p-2);
    for(unsigned m:{2,4,6,8,12,16,18,24,32,36,48,54,64,72}) {
        const Z next=m*p-1;
        if(!core.count(next) && could_prime(next))
            best=std::max(best,residue_path_cap(next,depth-1));
    }
    const R result=std::min(cap,R(ratio(p+1,p)*best));
    if(lookup.size()<100000)lookup.emplace(label,result);
    return result;
}
#endif
#ifdef JOINT_MASS_BOUND
using Score=uint64_t;
static_assert(sizeof(unsigned long)>=8, "The joint bound requires 64-bit GMP words");
const Score unit=Score(1)<<60;
const Z z_unit(static_cast<unsigned long>(unit));
Score scaled_ratio(unsigned numerator,const Z& denominator) {
    // All supported platforms have 64 bit unsigned long.
    if(mpz_fits_ulong_p(denominator.get_mpz_t())) {
        const unsigned long d=denominator.get_ui();
        __uint128_t num=__uint128_t(unit)*numerator;
        return static_cast<Score>((num+d-1)/d);
    }
    Z result=(z_unit*numerator+denominator-1)/denominator;
    return result.get_ui();
}
struct ChargedMove {unsigned mask,charge; Score score;};
bool low_mass_impossible(const std::vector<Z>& active,const Z& first,const Z& top,unsigned budget,
                         const std::vector<Move>& moves,const std::vector<const Leaf*>& eligible,
                         bool missing,const R& gain) {
    if(budget>6 || first>1000000)return false;
#ifdef FULL_PARENT_CUT
    const Z& cut=top;
#else
    const Z cut=std::min(Z(first*8),top);
#endif
    const unsigned size=active.size();
    const unsigned masks=1U<<size;
    std::array<std::vector<ChargedMove>,max_leaves> options;
    static std::array<std::array<Score,7>,max_masks> dp;
    dp[0].fill(0);
#ifdef FULL_PARENT_CUT
    static std::array<std::array<Score,7>,max_masks> available;
    for(unsigned mask=1;mask<masks;++mask)available[mask].fill(0);
#endif
    for(unsigned i=0;i<size;++i) {
        const Z supplier=std::min(Z(cut+1),Z(2*active[i]*first-1));
#ifdef FULL_PARENT_CUT
        available[1U<<i][0]=scaled_ratio(2,supplier-1);
#else
        options[i].push_back({1U<<i,0,scaled_ratio(2,supplier-1)});
#endif
    }
    for(const auto& move:moves) {
        if(move.p>cut)continue;
        unsigned n=2,d=1;
        if(mpz_fdiv_ui(move.p.get_mpz_t(),3)==2) {n=3; d=2;}
        else switch(mpz_fdiv_ui(move.p.get_mpz_t(),5)) {
            case 2:n=13;d=8;break;
            case 3:n=5;d=4;break;
            case 4:n=29;d=16;break;
        }
        Score cap=scaled_ratio(n,(move.p-1)*d);
#ifdef RESIDUE_PARENT_BOUND
        if(move.p<=1000000) {
            const R mass=residue_path_cap(move.p,2)-1;
            const Z rounded=(mass.get_num()*z_unit+mass.get_den()-1)/mass.get_den();
            cap=std::min(cap,static_cast<Score>(rounded.get_ui()));
        }
#endif
#ifdef FULL_PARENT_CUT
        auto& current=available[move.mask][move.charge];
        current=std::max(current,cap);
#else
        options[__builtin_ctz(move.mask)].push_back({move.mask,move.charge,cap});
#endif
    }
#ifdef FULL_PARENT_CUT
    for(unsigned mask=1;mask<masks;++mask)
        for(unsigned j=0;j<=budget;++j)
            if(available[mask][j])options[__builtin_ctz(mask)].push_back({mask,j,available[mask][j]});
#endif
    for(unsigned mask=1;mask<masks;++mask) {
        dp[mask].fill(0);
        const unsigned first_slot=__builtin_ctz(mask);
        for(const auto& move:options[first_slot]) if((move.mask&mask)==move.mask)
            for(unsigned j=move.charge;j<=budget;++j)
                dp[mask][j]=std::max(dp[mask][j],move.score+dp[mask^move.mask][j-move.charge]);
    }
    Score best=dp[masks-1][budget];
    if(missing) {
        best=0;
        for(const auto* option:eligible) {
            const Z num=option->cap.get_num()-option->cap.get_den();
            const Z den=option->cap.get_den();
            const Z cap=(num*z_unit+den-1)/den;
            best=std::max(best,dp[masks-1][budget-option->charge]+cap.get_ui());
        }
    }
    return (low-gain)*z_unit>lane*Z(static_cast<unsigned long>(best));
}
#endif

void visit(const std::vector<Z>& active,const Z& last,unsigned budget,const R& gain,const Z& leaf) {
    if(++nodes>max_nodes)throw std::runtime_error("cap");
    if(gain>=lane)return;
    if(gain>=low) {
        std::ostringstream message;
        message << "window hit gain " << gain << " leaf " << leaf << " budget " << budget << " active";
        for(const auto& p:active)message << ' ' << p;
        throw std::runtime_error(message.str());
    }
    const bool missing=leaf==0;
    const Z top=floor(1+2*static_cast<unsigned>(active.size()+missing)*lane/(low-gain));
    const Z first=std::max(Z(last+1),Z(floor(gain/(lane-gain))+1));
    if(top<first)return;
    R leaf_cap=1;
    std::vector<const Leaf*> eligible;
    if(missing) {
        for(const auto& l:options) if(l.p>=first && l.charge<=budget) {
            eligible.push_back(&l);
            leaf_cap=std::max(leaf_cap,l.cap);
        }
        if(eligible.empty())return;
    }
    std::vector<Z> pending;
    for(const auto& p:active)pending.push_back(std::min(Z(top+1),Z(2*p*first-1)));
#ifdef RESIDUE_PARENT_BOUND
    std::vector<R> pending_caps;
    for(const auto& fallback:pending)pending_caps.push_back(ratio(fallback+1,fallback-1));
#endif
    std::vector<Move> moves;
    const unsigned masks=1U<<active.size();
    // Product construction is complete before entering any recursive child.
    static std::array<Z,max_masks> products;
    const Z largest_factor=(top+1)/2;
    const Z too_large=largest_factor+1;
    products[0]=1;
    for(unsigned mask=1;mask<masks;++mask) {
        const unsigned lsb=mask&-mask;
        const unsigned i=__builtin_ctz(lsb);
        const auto& previous=products[mask^lsb];
        if(previous>largest_factor) {
            products[mask]=too_large;
            continue;
        }
        Z factor=previous*active[i];
        products[mask]=factor;
        for(unsigned j=0;j<=budget && 2*factor<=top+1;++j,factor*=3) {
            const Z approx=(first+1)/factor;
            const unsigned exponent=std::max(1U,static_cast<unsigned>(mpz_sizeinbase(approx.get_mpz_t(),2)-1));
            for(Z p=(factor<<exponent)-1;p<=top;p=2*p+1) if(p>=first && p!=leaf && could_prime(p) && !forbidden.count(p)) {
                moves.push_back({p,j,mask});
#ifdef RESIDUE_PARENT_BOUND
                const R continuation=residue_path_cap(p,2);
#endif
                for(unsigned bits=mask;bits;bits&=bits-1) {
                    const unsigned k=__builtin_ctz(bits);
                    pending[k]=std::min(pending[k],p);
#ifdef RESIDUE_PARENT_BOUND
                    pending_caps[k]=std::max(pending_caps[k],continuation);
#endif
                }
            }
        }
    }
    R path_cap=1;
    for(unsigned i=0;i<pending.size();++i) {
        R term=ratio(pending[i]+1,pending[i]-1);
#ifdef RESIDUE_PARENT_BOUND
        term=std::min(term,pending_caps[i]);
#endif
        path_cap*=term;
    }
    const R covered_gain=gain*path_cap;
    if(covered_gain*leaf_cap<low)return;
    if(missing && covered_gain<low) {
        eligible.erase(std::remove_if(eligible.begin(),eligible.end(),[&](const Leaf* option) {
            return covered_gain*option->cap<low;
        }),eligible.end());
        if(eligible.empty())return;
    }
#ifdef JOINT_MASS_BOUND
    if(low_mass_impossible(active,first,top,budget,moves,eligible,missing,gain))return;
#endif
    if(missing) {
        for(const auto* option:eligible) {
            if(option->p>top)break;
            auto next=active;
            next.push_back(option->p);
            std::sort(next.begin(),next.end());
            visit(next,option->p,budget-option->charge,gain*ratio(option->p+1,option->p),option->p);
        }
    }
    std::sort(moves.begin(),moves.end(),[](auto& a,auto& b){return a.p<b.p;});
    if(last==1 && list_first_moves) {
        std::cout<<"first nonleaves";
        for(const auto& move:moves)std::cout<<' '<<move.p;
        std::cout<<std::endl;
        return;
    }
    if(list_second_moves && last==forced_first_move) {
        std::cout<<"second nonleaves";
        for(const auto& move:moves)std::cout<<' '<<move.p;
        std::cout<<std::endl;
        return;
    }
    const Z* next_fixed=nullptr;
    const bool prefix_endpoint=!fixed_prefix_moves.empty() && last==fixed_prefix_moves.back();
    if(!fixed_prefix_moves.empty()) {
        if(last==1)next_fixed=&fixed_prefix_moves.front();
        else {
            auto where=std::find(fixed_prefix_moves.begin(),fixed_prefix_moves.end(),last);
            if(where!=fixed_prefix_moves.end() && where+1!=fixed_prefix_moves.end())next_fixed=&*(where+1);
        }
    }
    if(list_prefix_moves && prefix_endpoint) {
        std::cout<<"next nonleaves";
        for(const auto& move:moves)std::cout<<' '<<move.p;
        std::cout<<std::endl;
        return;
    }
    for(const auto& move:moves) {
        if(next_fixed && move.p!=*next_fixed)continue;
        if(slice_prefix_moves && prefix_endpoint && (move.p<second_move_lower || move.p>=second_move_upper))continue;
        if(last==1 && slice_first_moves && (move.p<first_move_lower || move.p>=first_move_upper))continue;
        if(last==1 && (list_second_moves || slice_second_moves) && move.p!=forced_first_move)continue;
        if(slice_second_moves && last==forced_first_move
           && (move.p<second_move_lower || move.p>=second_move_upper))continue;
        if(missing && move.p>=eligible.back()->p)break;
        std::vector<Z> next;
        for(unsigned i=0;i<active.size();++i) if(!(move.mask&(1U<<i)))next.push_back(active[i]);
        next.push_back(move.p);
        std::sort(next.begin(),next.end());
        visit(next,move.p,budget-move.charge,gain*ratio(move.p+1,move.p),leaf);
    }
}
int main(int argc,char** argv) {
    if(argc<4 || argc==9 || argc>10)return 2;
    const bool reserved_prefix=argc==7 && std::string(argv[4])=="prefix-gap";
    const bool prefix_only=argc==5 || reserved_prefix;
    const bool annulus=argc==7 && std::string(argv[6])=="annulus";
    list_first_moves=argc==7 && std::string(argv[6])=="first-options";
    list_second_moves=argc==8 && std::string(argv[6])=="second-options";
    slice_second_moves=argc==10 && std::string(argv[6])=="second-slice";
    list_prefix_moves=argc==8 && std::string(argv[6])=="prefix-options";
    slice_prefix_moves=argc==10 && std::string(argv[6])=="prefix-slice";
    if(argc==10 && !slice_second_moves && !slice_prefix_moves)return 2;
    slice_first_moves=argc==8 && !list_second_moves && !list_prefix_moves;
    if(argc==7 && !annulus && !list_first_moves && !reserved_prefix)return 2;
    if(slice_first_moves) {
        first_move_lower=Z(argv[6]);
        first_move_upper=Z(argv[7]);
        if(first_move_lower>=first_move_upper)return 2;
    }
    if(list_second_moves || slice_second_moves)forced_first_move=Z(argv[7]);
    if(list_prefix_moves || slice_prefix_moves) {
        std::istringstream labels(argv[7]);
        std::string label;
        while(std::getline(labels,label,','))fixed_prefix_moves.emplace_back(label);
        if(fixed_prefix_moves.empty() || fixed_prefix_moves.front()<=1
           || std::adjacent_find(fixed_prefix_moves.begin(),fixed_prefix_moves.end(),std::greater_equal<Z>())
              !=fixed_prefix_moves.end())return 2;
    }
    if(slice_second_moves || slice_prefix_moves) {
        second_move_lower=Z(argv[8]);
        second_move_upper=Z(argv[9]);
        if(second_move_lower>=second_move_upper)return 2;
    }
    if(prefix_only)low=target-R(1,Z(1)<<std::stoul(argv[reserved_prefix ? 5 : 4]));
    const unsigned reserve=reserved_prefix ? std::stoul(argv[6]) : 0;
    if(reserve>12)return 2;
    max_nodes=std::stoull(argv[3]);
    const unsigned start=std::stoul(argv[1]),stop=std::stoul(argv[2]);
    uint64_t completed=0,all_nodes=0;
    unsigned k=0,size;
    while(k<stop && std::cin>>size) {
        if(size<6 || size>=max_leaves)throw std::runtime_error("Expected a prefix of six to eight leaves");
        std::vector<Z> active(size);
        forbidden=core;
        R gain=1;
        unsigned spent=reserve;
        for(auto& p:active) {std::cin>>p; forbidden.insert(p);gain*=ratio(p+1,p);spent+=charge(p+1);}
        unsigned count;
        std::cin>>count;
        options.resize(count);
        for(auto& l:options) {std::cin>>l.p>>l.charge>>l.cap; l.cap.canonicalize();}
        if(k>=start) {
            nodes=0;
            if(spent>12) {
                ++completed;
                std::cout<<"closed "<<k<<" leaves "<<count<<" nodes 0"<<std::endl;
                ++k;
                continue;
            }
            const unsigned budget=12-spent;
            small_primes.clear();
            primes.clear();
            if(argc>=6 && !prefix_only) {
                const unsigned leaf_start=std::stoul(argv[4]),leaf_stop=std::stoul(argv[5]);
                if(leaf_start>=leaf_stop || leaf_stop>options.size())return 2;
                for(unsigned i=leaf_start;i<leaf_stop;++i) {
                    const auto& option=options[i];
                    auto fixed=active;
                    R selected_gain=gain;
                    Z selected_leaf=-1;
                    if(annulus) {
                        lane=target*ratio(option.p,option.p+1);
                        low=(target-R(1,Z(1)<<126))/option.cap;
                    } else {
                        fixed.push_back(option.p);
                        selected_gain*=ratio(option.p+1,option.p);
                        selected_leaf=option.p;
                    }
                    nodes=0;
                    try {
                        visit(fixed,Z(1),budget-option.charge,selected_gain,selected_leaf);
                        if(list_first_moves || list_second_moves || list_prefix_moves)continue;
                        ++completed; all_nodes+=nodes;
                        std::cout<<"closed fixed "<<k<<' '<<i<<" leaf "<<option.p<<" nodes "<<nodes<<std::endl;
                    } catch(const std::runtime_error& err) {
                        std::cout<<"open fixed "<<k<<' '<<i<<" leaf "<<option.p<<" nodes "<<nodes<<" "<<err.what()<<std::endl;
                    }
                }
            } else try {
                visit(active,Z(1),budget,gain,Z(prefix_only ? -1 : 0));
                ++completed; all_nodes+=nodes;
                std::cout<<"closed "<<k<<" leaves "<<count<<" nodes "<<nodes<<std::endl;
            } catch(const std::runtime_error& err) {
                std::cout<<"open "<<k<<" leaves "<<count<<" nodes "<<nodes<<" "<<err.what()<<std::endl;
            }
        }
        ++k;
    }
    std::cout<<"complete "<<completed<<" nodes "<<all_nodes<<std::endl;
}
