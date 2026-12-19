// Standalone paired binary forest verification. Compile with -lgmpxx -lgmp.
#include <gmpxx.h>
#include <vector>
#include <iostream>
#include <algorithm>
#include <stdexcept>
using Z=mpz_class;
using V=std::vector<Z>;
unsigned long long states=0,total=0;
Z q,largest;
unsigned minA=1, paid;
void search(const Z& seen,const V& roots,unsigned m, const Z& costpow,const Z& denom) {
    ++states;
    // A=costpow/denom, T=2u/(u+1), u=max(2^minA,costpow/2)
    Z u=Z(1)<<minA;
    if(costpow>2*u)u=costpow/2;
    Z num=2*u*denom, gap=num-costpow*(u+1);
    if(gap<=0){
        std::cout<<"close "<<q<<" "<<paid<<" "<<seen<<" "<<denom<<" "<<costpow<<std::endl;
        if(gap<0)throw std::runtime_error("gap");
        u=costpow; num=2*u*denom; gap=num-costpow*(u+1);
    }
    Z H=(2*roots.size()+8+2*m)*num/gap+1;
    largest=std::max(largest,H);
    if(H<=seen)return;
    // Enumerate subsets by increasing indices. Odd products only grow.
    auto subsets=[&](auto&& visit, size_t i, const Z& odd, V& rest)->void{
        if(2*odd>H+1)return;
        if(i<roots.size()){
            rest.push_back(roots[i]);
            visit(visit,i+1,odd,rest);
            rest.pop_back();
            visit(visit,i+1,odd*roots[i],rest);
            return;
        }
        Z part=odd;
        for(unsigned h=0;h<=m;h++,part*=q){
            if(2*part>H+1)break;
            Z w=(seen+1)/part;
            unsigned shift=mpz_sizeinbase(w.get_mpz_t(),2);
            for(Z x=part<<shift;x<=H+1;x*=2,shift++){
                Z p=x-1;
                if(p<=5 || p==q || costpow*x>=2*denom*p)continue;
                if(!mpz_probab_prime_p(p.get_mpz_t(),12))continue;
                Z D=denom/part;
                if(D*part!=denom)throw std::runtime_error("non-divisor");
                rest.push_back(p);
                search(p,rest,m-h,costpow<<shift,D*p);
                rest.pop_back();
            }
        }
    };
    V rest;
    subsets(subsets,0,1,rest);
}


int main(){
    unsigned count=0;
    while(std::cin>>q>>paid){
        unsigned c=0;
        while((1u<<c)*(paid?3:1)<q)c++;
        Z D=q*(paid?1:3), B=Z(4)<<c;
        states=0;
        search(2,paid?V{}:V{3},1,B,D);
        total+=states;
        count++;
        if(count%1000==0)std::cerr<<count<<" "<<q<<" "<<total<<std::endl;
    }
    std::cout<<"cases "<<count<<" states "<<total<<" maxH "<<largest<<std::endl;
}
