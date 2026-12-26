// Alternate test. Keep negative prefix residues, and multiply modulo
// 2^(n+1) by schoolbook arithmetic. Try zeros first on tied prefixes.
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <array>
#include <algorithm>
using namespace std;
using W=uint64_t;
struct Bits{
    W a[9]{};
    void set(int j){a[j/64]|=W(1)<<(j%64);}
    bool bit(int j)const{return (a[j/64]>>(j%64))&1;}
    bool operator==(const Bits&)const=default;
};
Bits multiply(const Bits& u,const Bits& v,int m){
    Bits w;
    for(int i=0;i<m;i++){
        __uint128_t carry=0;
        for(int j=0;i+j<m;j++){
            carry+=__uint128_t(u.a[i])*v.a[j]+w.a[i+j];
            w.a[i+j]=W(carry);
            carry>>=64;
        }
    }
    return w;
}
constexpr int primes[]={61,59,53,47,43,41,37,31,29,23,19,17,13,11,7,5,3};
constexpr int N=size(primes);
struct Track{Bits bits;int last;W seen[N];int neg[N];};
using State=array<const Track*,4>;
int power[550][N],b,stop;
W counts[550],types[5];
bool mark(const Track& old,int n,Track& next){
    if((n-old.last)%4!=1)return false;
    for(int i=N-1;i>=0;i--){
        int p=primes[i];
        next.seen[i]=old.seen[i]|(W(1)<<old.neg[i]);
        if(next.seen[i]==(W(1)<<p)-1)return false;
        if(n-old.last>=48)next.seen[i]=W(1)<<old.neg[i];
        int x=old.neg[i]-power[n][i];
        next.neg[i]=x<0?x+p:x;
    }
    next.bits=old.bits;
    next.bits.set(n);
    next.last=n;
    return true;
}
bool run(const Bits& a,int lo,int hi,bool expected){
    for(int j=lo;j<hi;j++)if(a.bit(j)!=expected)return false;
    return true;
}
void scan(const State& q,int n,int used=0){
    counts[n]++;
    if(n==450 || n==544){
        int special=0,other=0;
        for(auto a:q){
            auto& v=a->bits;
            if(run(v,0,256,1)&&run(v,256,n==450?376:512,0)
                &&(n==450||run(v,512,541,1)))special++;
            if(run(v,0,n==450?376:541,1))other++;
        }
        if(special!=1||other!=3)abort();
        if(n==544)return;
    }
    int m=n/64+1;
    Bits u=multiply(q[0]->bits,q[2]->bits,m);
    Bits v=multiply(q[1]->bits,q[3]->bits,m);
    Bits t=multiply(u,v,m);
    // Product t is the inverse of 1+2^b mod 2^n, so lower
    // bits are known. Add t shifted b bits explicitly.
    W carry=0,top=0;
    for(int j=0;j<m;j++){
        W x=0;
        if(j>=b/64){
            x=t.a[j-b/64]<<(b%64);
            if(b%64&&j>b/64)x|=t.a[j-b/64-1]>>(64-b%64);
        }
        __uint128_t sum=__uint128_t(x)+t.a[j]+carry;
        top=W(sum);carry=W(sum>>64);
    }
    int wanted=(top>>(n%64))&1;
    Track next[4];
    int can=0,ties=0,start=0;
    for(int i=0;i<4;i++){
        if(n-q[i]->last==5)start|=1<<i;
        if(mark(*q[i],n,next[i]))can|=1<<i;
        if(i<3&&q[i]->bits==q[i+1]->bits)ties|=1<<i;
    }
    for(int i=0;i<8;i++){
        int k=i+8*(__builtin_parity(i)^wanted);
        if((k&~can)||(k&ties&~(k>>1)))continue;
        int cost=used+__builtin_popcount(start&~k);
        if(cost>1)continue;
        scan({(k&1)?next:q[0],(k&2)?next+1:q[1],(k&4)?next+2:q[2],(k&8)?next+3:q[3]},n+1,cost);
    }
}
int main(){
    for(int i=0;i<N;i++){
        int p=primes[i],v=1;
        for(int j=540*(p-1);j>=0;j--){
            if(j<=545)power[j][i]=v;
            v=(v+(v%2)*p)/2;
        }
    }
    for(auto [scale,start]:{pair{256,225}}){
        b=scale;stop=544;
        for(auto& c:counts)c=0;
        Track root{};
        root.last=start-1;
        for(int j=0;j<start;j++)root.bits.set(j);
        for(int i=0;i<N;i++){
            int p=primes[i];
            for(int j=0;j<start;j++)root.seen[i]|=W(1)<<((p+1-power[j][i])%p);
            root.neg[i]=(p+1-power[start][i])%p;
        }
        scan({&root,&root,&root,&root},start);
        for(int n=start;n<=stop;n++)printf("%d %llu\n",n-start,(unsigned long long)counts[n]);
        fflush(stdout);
    }
    return counts[450]!=873 || counts[544]!=11;
}
