// Four odd words with product 1 mod 2^200, each beginning in four low ones.
// Require the marked prefixes of each word to omit one residue per test prime.
#include <boost/multiprecision/cpp_int.hpp>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>

using U=boost::multiprecision::uint256_t;
using W=std::uint64_t;
constexpr std::array primes{3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61};
constexpr int N=primes.size(), precision=200;
struct Arm { U word; W mask[N]; int res[N]; };
int powers[precision][N];
W counts[precision+1], labelled[precision+1];

bool append(const Arm& a,int j,Arm& b) {
    for(int i=0;i<N;i++) {
        int v=a.res[i], p=primes[i];
        W x=a.mask[i]&~(W(1)<<v);
        if(!x)return false;
        b.mask[i]=x;
        int w=v+powers[j][i];
        b.res[i]=w>=p?w-p:w;
    }
    b.word=a.word;
    bit_set(b.word,j);
    return true;
}
void visit(const Arm& a,const Arm& b,const Arm& c,const Arm& d,int j) {
    // Decreasing lexicographic order, comparing the low bit first.
    int eq=(a.word==b.word?2:0)|(b.word==c.word?4:0)|(c.word==d.word?8:0);
    constexpr int orbit[8]={24,12,12,4,12,6,4,1};
    ++counts[j];
    labelled[j]+=orbit[eq/2];
    if(j==precision) {
        const U mask=(U(1)<<169)-1;
        if((a.word&b.word&c.word&d.word&mask)!=mask)std::abort();
        return;
    }
    int parity=bit_test(U(a.word*b.word*c.word*d.word-1),j);
    Arm w,x,y,z;
    int bad=(!append(a,j,w))+2*(!append(b,j,x))+4*(!append(c,j,y))+8*(!append(d,j,z));
    for(unsigned k=0;k<16;k++) {
        // At tied prefixes, a one requires a one in the preceding arm.
        if(__builtin_parity(k)!=parity||(k&bad)||(k&eq&~(k<<1)))continue;
        visit((k&1)?w:a,(k&2)?x:b,(k&4)?y:c,(k&8)?z:d,j+1);
    }
}
int main() {
    Arm a{};
    for(int i=0;i<N;i++) {
        int p=primes[i];
        a.mask[i]=(W(1)<<p)-1;
        powers[0][i]=1;
        for(int j=1;j<precision;j++) powers[j][i]=2*powers[j-1][i]%p;
    }
    for(int j=0;j<4;j++) {
        Arm b;
        if(!append(a,j,b))std::abort();
        a=b;
    }
    visit(a,a,a,a,4);
    W total=0,l=0;
    for(int j=4;j<=precision;j++) {
        std::printf("%d %llu %llu\n",j,(unsigned long long)counts[j],(unsigned long long)labelled[j]);
        total+=counts[j];l+=labelled[j];
    }
    std::printf("total %llu %llu\n",(unsigned long long)total,(unsigned long long)l);
    return total!=26606403 || !counts[precision];
}
