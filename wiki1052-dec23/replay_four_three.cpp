// Independent labelled replay, portable C++20 with no external library.
// At each position maintain the integer (15ABC-1)/2^j in 192 low bits.
// Six 32-bit limbs and carries are enough since j never exceeds 185.
#include <array>
#include <bit>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
using namespace std;

using word = uint64_t;
struct Nat {
    array<uint32_t,6> v{};
    Nat add(const Nat& a) const {
        Nat b; word w=0;
        for(int i=0;i<6;i++) {
            w+=word(v[i])+a.v[i];
            b.v[i]=uint32_t(w);
            w>>=32;
        }
        return b;
    }
    Nat half() const {
        Nat b;
        for(int i=0;i<6;i++) b.v[i]=(v[i]>>1)|(i==5?0:v[i+1]<<31);
        return b;
    }
    bool odd() const {return v[0]&1;}
};
constexpr int P[]={3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61};
constexpr int N=size(P);
struct Prefix {
    // At a marked position, test the current precursor.  Keep coordinates
    // multiplied by 2^j, so a mark adds 2^j modulo each prime.
    word viable[N];
    int increment[N];
};
int power[185][N];
bool mark(const Prefix& a,Prefix& b,int j) {
    for(int i=0;i<N;i++) {
        int neg=(a.increment[i]?P[i]-a.increment[i]:0);
        b.viable[i]=a.viable[i]&~(word(1)<<neg);
        if(!b.viable[i])return false;
        int next=a.increment[i]+power[j][i];
        b.increment[i]=next>=P[i]?next-P[i]:next;
    }
    return true;
}
// Track 15 times each product of two, and each single, for exact updates.
struct Carry {
    Nat err, single[3],pair[3]; // pair[i] omits factor i
};
Nat timesPow2(const Nat& a,int j) {
    Nat result;
    for(int i=j/32;i<6;i++){
        result.v[i]=a.v[i-j/32]<<(j%32);
        if(j%32 && i>j/32)result.v[i]|=a.v[i-j/32-1]>>(32-j%32);
    }
    return result;
}
const Nat fifteen{{15}};
Carry nextCarry(Carry s,int j,int bits) {
    for(int i=0;i<3;i++)if(bits>>i&1){
        s.err=s.err.add(s.pair[i]);
        for(int l=0;l<3;l++)if(l!=i)s.pair[l]=s.pair[l].add(timesPow2(s.single[3-l-i],j));
        s.single[i]=s.single[i].add(timesPow2(fifteen,j));
    }
    if(s.err.odd())abort();
    s.err=s.err.half();
    return s;
}
word counts[186];
void search(int j, const Prefix* a,const Prefix* b,const Prefix* c,const Carry& s) {
    counts[j]++;
    if(j==185) return;
    Prefix A,B,C;
    int bad=(!mark(*a,A,j))+2*(!mark(*b,B,j))+4*(!mark(*c,C,j));
    for(unsigned z=0;z<4;z++){
        int bits=z+4*((popcount(z)+s.err.odd())&1);
        if(bits&bad)continue;
        search(j+1,bits&1?&A:a,bits&2?&B:b,bits&4?&C:c,nextCarry(s,j,bits));
    }
}
int main() {
    Prefix init{};
    for(int i=0;i<N;i++){
        power[0][i]=1;
        for(int j=1;j<185;j++)power[j][i]=2*power[j-1][i]%P[i];
        init.viable[i]=(word(1)<<(P[i]-1))-2; // P avoids 0,-1
        init.increment[i]=3%P[i];
    }
    Carry s;
    s.err.v[0]=101;
    for(int i=0;i<3;i++){s.single[i].v[0]=45;s.pair[i].v[0]=135;}
    search(2,&init,&init,&init,s);
    word total=0;
    for(int j=2;j<=185;j++){
        total+=counts[j];
        printf("%d %llu\n",j,(unsigned long long)counts[j]);
    }
    printf("total %llu\n",(unsigned long long)total);
    return counts[185]!=0;
}
