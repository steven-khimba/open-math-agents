// Shared-prefix traversal of the necessary retained-eight gain annuli.
#define main standard_continuation_main
#include "check_q3_e19_t2_seven_continue.cpp"
#undef main

struct Annulus { R low, high; bool hit=false; };
std::vector<Annulus> annuli;

void visit_annuli(const std::vector<Z>& active,const Z& last,unsigned available,
           const R& gain,uint64_t candidates) {
    if(++nodes>max_nodes)throw std::runtime_error("cap");
    bool have=false;
    unsigned budget=0;
    Z top=0,first=0;
    for(unsigned i=0;i<options.size();++i) if(candidates&(uint64_t(1)<<i)) {
        auto& ann=annuli[i];
        const auto& option=options[i];
        if(ann.hit || option.p==last || option.charge>available || gain>=ann.high) {
            candidates&=~(uint64_t(1)<<i);
            continue;
        }
        if(gain>=ann.low) {
            ann.hit=true;
            candidates&=~(uint64_t(1)<<i);
            continue;
        }
        const Z opt_top=floor(1+2*static_cast<unsigned>(active.size())*ann.high/(ann.low-gain));
        const Z opt_first=std::max(Z(last+1),Z(floor(gain/(ann.high-gain))+1));
        if(opt_top<opt_first) {
            candidates&=~(uint64_t(1)<<i);
            continue;
        }
        top=std::max(top,opt_top);
        first=have ? std::min(first,opt_first) : opt_first;
        budget=std::max(budget,available-option.charge);
        if(have) {
            low=std::min(low,ann.low);
            lane=std::max(lane,ann.high);
        } else {
            low=ann.low;lane=ann.high;have=true;
        }
    }
    if(!have)return;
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
            for(Z p=(factor<<exponent)-1;p<=top;p=2*p+1) if(p>=first && could_prime(p) && !forbidden.count(p)) {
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
    if(gain*path_cap<low)return;
#ifdef JOINT_MASS_BOUND
    if(low_mass_impossible(active,first,top,budget,moves,{},false,gain))return;
#endif
    std::sort(moves.begin(),moves.end(),[](auto& a,auto& b){return a.p<b.p;});
    for(const auto& move:moves) {
        std::vector<Z> next;
        for(unsigned i=0;i<active.size();++i) if(!(move.mask&(1U<<i)))next.push_back(active[i]);
        next.push_back(move.p);
        std::sort(next.begin(),next.end());
        visit_annuli(next,move.p,available-move.charge,gain*ratio(move.p+1,move.p),candidates);
    }
}
int main(int argc,char** argv) {
    if(argc!=4)return 2;
    const unsigned start=std::stoul(argv[1]), stop=std::stoul(argv[2]);
    max_nodes=std::stoull(argv[3]);
    unsigned k=0,size;
    while(k<stop && std::cin>>size) {
        if(size!=8)throw std::runtime_error("Expected eight fixed leaves");
        std::vector<Z> active(size);
        forbidden=core;
        R gain=1;
        unsigned spent=0;
        for(auto& p:active) {std::cin>>p; forbidden.insert(p);gain*=ratio(p+1,p);spent+=charge(p+1);}
        unsigned count;
        std::cin>>count;
        if(count>63 || spent>12)throw std::runtime_error("Invalid count or charge");
        options.resize(count);
        annuli.clear();
        for(auto& l:options) {
            std::cin>>l.p>>l.charge>>l.cap;
            l.cap.canonicalize();
            annuli.push_back({(target-R(1,Z(1)<<126))/l.cap,target*ratio(l.p,l.p+1),false});
        }
        if(k>=start) {
            small_primes.clear();primes.clear();nodes=0;
            try {
                visit_annuli(active,Z(1),12-spent,gain,(uint64_t(1)<<count)-1);
                unsigned closed=0;
                for(unsigned i=0;i<count;++i) {
                    if(!annuli[i].hit)++closed;
                    std::cout<<(annuli[i].hit?"relaxed":"excluded")<<' '<<k<<' '<<i<<" leaf "<<options[i].p<<std::endl;
                }
                std::cout<<"terminal "<<k<<" leaves "<<count<<" excluded "<<closed<<" nodes "<<nodes<<std::endl;
            } catch(const std::runtime_error& error) {
                std::cout<<"open "<<k<<" leaves "<<count<<" nodes "<<nodes<<' '<<error.what()<<std::endl;
            }
        }
        ++k;
    }
}
