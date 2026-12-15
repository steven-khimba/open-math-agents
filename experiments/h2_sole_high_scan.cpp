// Discovery only. A hit is rechecked arithmetically by the Python verifier.
#include <cstdint>
#include <iostream>
#include <numeric>
using U=std::uint64_t;
using Wide=unsigned __int128;
int main() {
    constexpr U wheel=3ULL*5*7*11*13*17*19*23*29*31*37*41*43*47;
    for(unsigned t=9;t<=60;++t) {
        const U maxk=std::min<U>((U(1)<<20),(~U(0))>>(t+1));
        for(U k=1;k<=maxk;++k) {
            U q=(k<<(t+1))+1;
            if(std::gcd(q,wheel)!=1) continue;
            for(U z:{11,17,19,23,41,53,257}) {
                U a=z;
                for(unsigned j=0;j<t;++j) a=Wide(a)*a%q;
                if(a==q-1) std::cout<<z<<" "<<t<<" "<<q<<'\n';
            }
        }
        std::cout.flush();
    }
}
