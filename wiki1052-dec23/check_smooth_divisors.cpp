// Prime divisors of 2^b+1 with b a power of two at least 8192.
// Testing the congruence without a final primality test is sufficient.
#include <cstdint>
#include <cstdio>
#include <vector>
#include <algorithm>
using u64=std::uint64_t;
int main(){
    constexpr u64 step=32768, cap=12000000000000ULL, block=1<<19;
    std::vector<std::pair<u64,u64>> primes;
    for(u64 p=3;p<20000;p+=2){
        bool prime=true;
        for(u64 i=3;i*i<=p;i+=2)if(p%i==0){prime=false;break;}
        if(!prime)continue;
        u64 j=0;
        while((step*j+1)%p)++j;
        primes.emplace_back(p,j);
    }
    std::vector<bool> alive(block);
    for(u64 lo=1;lo<=cap/step;lo+=block){
        std::fill(alive.begin(),alive.end(),true);
        for(auto [p,r]:primes)
            for(u64 j=(r+p-lo%p)%p;j<block;j+=p)alive[j]=false;
        for(u64 j=0;j<block && j+lo<=cap/step;++j)if(alive[j]){
            u64 q=1+step*(lo+j), x=2;
            for(u64 b=1;(q-1)%(4*b)==0;b*=2){
                if(b>=8192 && x==q-1)std::printf("%llu %llu\n",(unsigned long long)b,(unsigned long long)q);
                x=(__uint128_t)x*x%q;
            }
        }
    }
}
