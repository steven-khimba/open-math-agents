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
int power[531][N],b,stop;
W counts[531],types[5];
bool mark(const Track& old,int n,Track& next){
    if(old.last<0)return false;
    for(int i=N-1;i>=0;i--){
        int p=primes[i];
        next.seen[i]=old.seen[i]|(W(1)<<old.neg[i]);
        if(next.seen[i]==(W(1)<<p)-1)return false;
        int x=old.neg[i]-power[n][i];
        next.neg[i]=x<0?x+p:x;
    }
    next.bits=old.bits;
    next.bits.set(n);
    next.last=(n-old.last==1||n-old.last==5)?n:-1;
    return true;
}
void check(const State& q){
    int ones=0;
    for(auto a:q){
        bool bit=a->bits.bit(375);
        ones+=bit;
        for(int j=bit?0:315;j<=375;j++)if(a->bits.bit(j)!=bit)abort();
    }
    // Compute carry by single columns, independent of the wide product.
    int c=4;
    for(int j=0;j<150;j++){
        for(auto a:q)c+=a->bits.bit(j+225);
        c-=j==31;
        if(c%2)abort();
        c/=2;
    }
    if(c!=ones)abort();
    types[ones]++;
}
void scan(const State& q,int n){
    counts[n]++;
    if(n==stop)abort();
    if(b==256&&n==450)check(q);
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
    int can=0,ties=0;
    for(int i=0;i<4;i++){
        if(mark(*q[i],n,next[i]))can|=1<<i;
        if(i<3&&q[i]->bits==q[i+1]->bits)ties|=1<<i;
    }
    for(int i=0;i<8;i++){
        int k=i+8*(__builtin_parity(i)^wanted);
        if((k&~can)||(k&ties&~(k>>1)))continue;
        scan({(k&1)?next:q[0],(k&2)?next+1:q[1],(k&4)?next+2:q[2],(k&8)?next+3:q[3]},n+1);
    }
}
int main(){
    for(int i=0;i<N;i++){
        int p=primes[i],v=1;
        for(int j=540*(p-1);j>=0;j--){
            if(j<=530)power[j][i]=v;
            v=(v+(v%2)*p)/2;
        }
    }
    for(auto [scale,start]:{pair{4,4},pair{8,5},pair{16,6},pair{32,7},pair{64,8},pair{128,9},pair{256,225}}){
        b=scale;stop=max(110,2*b+18);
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
        for(int n=start;n<=stop;n++)printf("%d %d %llu\n",b,n,(unsigned long long)counts[n]);
        fflush(stdout);
    }
    for(int i=0;i<=4;i++)fprintf(stderr,"%d all-ones words: %llu\n",i,(unsigned long long)types[i]);
}
