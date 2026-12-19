// Standalone unpaired binary forest verification. Compile with -lgmpxx -lgmp.
#include <gmpxx.h>
#include <vector>
#include <iostream>
#include <algorithm>
#include <stdexcept>
using Z=mpz_class;
using V=std::vector<Z>;
unsigned long long states=0,total=0;
Z q,largest;
unsigned minA;
bool search(const Z& seen,const V& roots,unsigned m, const Z& costpow,const Z& denom) {
    ++states;
    // A=costpow/denom, T=2u/(u+1), u=max(2^minA,costpow/2)
    Z u=Z(1)<<minA;
    if(costpow>2*u)u=costpow/2;
    Z num=2*u*denom, gap=num-costpow*(u+1);
    if(gap<=0){
        std::cout<<"close "<<q<<" "<<seen<<" "<<denom<<" "<<costpow<<std::endl;
        return false;
    }
    Z H=(2*roots.size()+8+2*m)*num/gap+1;
    largest=std::max(largest,H);
    if(H<=seen)return true;
    if(roots.size()>=60)throw std::runtime_error("roots");
    for(unsigned long mask=0;mask<(1UL<<roots.size());mask++){
        Z odd=1;
        V rest;
        for(unsigned j=0;j<roots.size();j++)
            if(mask>>j&1)odd*=roots[j];else rest.push_back(roots[j]);
        for(unsigned h=0;h<=m;h++,odd*=q){
            if(2*odd>H+1)break;
            Z w=(seen+1)/odd;
            unsigned shift=mpz_sizeinbase(w.get_mpz_t(),2);
            for(Z x=odd<<shift;x<=H+1;x*=2,shift++){
                Z p=x-1;
                if(p==3 || p==5 || p==q || costpow*x>=2*denom*p)continue;
                if(!mpz_probab_prime_p(p.get_mpz_t(),12))continue;
                Z D=denom/odd;
                if(D*odd!=denom)throw std::runtime_error("non-divisor");
                rest.push_back(p);
                if(!search(p,rest,m-h,costpow<<shift,D*p))return false;
                rest.pop_back();
            }
        }
    }
    return true;
}
int main(int argc,char**argv){
    if(argc!=3)return 2;
    unsigned m=std::stoul(argv[1]);minA=std::stoul(argv[2]);
    unsigned count=0,fail=0;
    while(std::cin>>q){
        Z D;
        mpz_pow_ui(D.get_mpz_t(),q.get_mpz_t(),m);
        Z B=Z(1)<<mpz_sizeinbase(D.get_mpz_t(),2);
        states=0;
        if(B*8>=10*D)continue; if(!search(2,{},m,B*8,D*5))fail++;
        total+=states;
        if(++count%500==0||states>100000)std::cout<<"progress "<<count<<" "<<q<<" "<<states<<" "<<total<<std::endl;
    }
    std::cout<<"bases "<<count<<" states "<<total<<" maxH "<<largest<<" unresolved "<<fail<<std::endl;
    return fail||!count;
}
