// Five words for Y(b) times a product of five endpoints, or scale 1.
// With scale 1, check only the case when some word is 15 mod 32.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <bit>
using namespace std;
using W=uint64_t;
using U=__uint128_t;
constexpr int primes[]={3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61};
constexpr int N=size(primes), end_bits=120;
struct Arm{int zeros=0;U word;W mask[N];int res[N];};
using State=array<Arm,5>;
int powers[end_bits][N];
W counts[end_bits+1];
int scale;
bool mark(const Arm& a,int j,Arm& b){
    for(int i=0;i<N;i++){
        int v=a.res[i],p=primes[i];
        W x=a.mask[i]&~(W(1)<<v);
        if(!x)return false;
        b.mask[i]=x;
        int w=v+powers[j][i];
        b.res[i]=w>=p?w-p:w;
    }
    b.word=a.word|(U(1)<<j);
    b.zeros=0;
    return true;
}
void dfs(const State& q,int j) {
    counts[j]++;
    if(j==end_bits)abort();
    int bad=0,eq=0,must=0;
    U prod=scale?1+(U(1)<<scale):1;
    State next;
    for(int k=0;k<5;k++){
        const auto& a=q[k];
        prod*=a.word;
        if((a.zeros&&a.zeros<4)||!mark(a,j,next[k]))bad|=1<<k;
        if(a.zeros==4)must|=1<<k;
        if(k&&a.word==q[k-1].word)eq|=1<<k;
    }
    // Current product is -1 mod 2^j. Appending a one toggles bit j.
    int parity=1^int((prod>>j)&1);
    if(must&bad)return;
    for(int k=0;k<32;k++){
        if(!scale&&j==4&&k==31)continue;
        if((popcount(unsigned(k))&1)!=parity||(k&bad)||(k&eq&~(k<<1))||(k&must)!=must)continue;
        State w;
        for(int i=0;i<5;i++){
            if((k>>i)&1)w[i]=next[i];
            else {w[i]=q[i];w[i].zeros++;}
        }
        dfs(w,j+1);
    }
}
int main(){
    for(int b:{4,8,16,32,64,0}){
        scale=b;
        int first=b?bit_width(unsigned(b))+1:4;
        fill(begin(counts),end(counts),0);
        Arm a{};
        for(int i=0;i<N;i++){
            int p=primes[i]; a.mask[i]=(W(1)<<p)-1;powers[0][i]=1;
            for(int j=1;j<end_bits;j++)powers[j][i]=(2*powers[j-1][i])%p;
        }
        for(int j=0;j<first;j++){Arm m;if(!mark(a,j,m))abort();a=m;}
        State q;q.fill(a);
        dfs(q,first);
        for(int j=first;j<=end_bits;j++)printf("%d %d %llu\n",b,j,(unsigned long long)counts[j]);
        fflush(stdout);
    }
}
