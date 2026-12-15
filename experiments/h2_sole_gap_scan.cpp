// Search a larger multiplier range at the first missing valuations.
// The separate certificate verifier supplies all primality and collision proofs.
#include <cstdint>
#include <iostream>
#include <vector>
#include <utility>
using U=std::uint64_t;
using Wide=unsigned __int128;
int main() {
    constexpr unsigned size=1u<<20;
    std::vector<unsigned> primes;
    for(unsigned p=3;p<4000;p+=2){
        bool ok=true;
        for(auto q:primes)if(p%q==0){ok=false;break;}
        if(ok) primes.push_back(p);
    }
    for(auto [z,t]:std::vector<std::pair<U,unsigned>>{{41,16},{257,19},{41,13},{19,12},{11,12},{23,11},{17,9},{53,10}}){
        std::vector<unsigned> starts;
        for(auto p:primes) {
            unsigned k=p-1;
            for(unsigned j=0;j<t+1;++j) k=(k+(k%2?p:0))/2;
            starts.push_back(k);
        }
        for(U base=size;base<(U(1)<<29);base+=size){
            std::vector<unsigned char> composite(size);
            for(unsigned i=0;i<primes.size();++i){
                auto p=primes[i];
                for(unsigned j=(starts[i]+p-base%p)%p;j<size;j+=p)composite[j]=1;
            }
            for(unsigned j=0;j<size;++j)if(!composite[j]){
                U q=((base+j)<<(t+1))+1;
                U a=z;
                for(unsigned step=0;step<t;++step)a=Wide(a)*a%q;
                if(a==q-1)std::cout<<z<<" "<<t<<" "<<q<<std::endl;
            }
        }
        std::cerr<<"Checked "<<z<<" "<<t<<std::endl;
    }
}
