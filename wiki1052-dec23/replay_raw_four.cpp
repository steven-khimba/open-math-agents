// Labelled walk. Arithmetic via independent schoolbook products of pairs.
// Residues are tracked in the coordinates of the endpoint.
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <bit>
#include <array>
using namespace std;
using W=uint64_t;
using Wide=__uint128_t;
struct Number {
    W a[4]{};
    int bit(int n) const {return (a[n/64]>>(n%64))&1;}
    void set(int n){a[n/64]|=W(1)<<(n%64);}
};
Number mul(const Number& x,const Number& y,int limbs) {
    Number r;
    for(int i=0;i<limbs;i++){
        Wide carry=0;
        for(int k=0;k+i<limbs;k++){
            carry+=Wide(x.a[i])*y.a[k]+r.a[k+i];
            r.a[k+i]=W(carry);
            carry>>=64;
        }
    }
    return r;
}
constexpr int primes[]={3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61};
constexpr int N=size(primes);
struct Track {
    Number v;
    W mask[N];
    int neg[N];
};
// Mask of possible endpoint residues. Prefix sign is reversed relative to
// check_raw_four. Compute powers by repeated modular halving in main.
int pow2[201][N];
bool include(const Track& old,Track& next,int n) {
    for(int i=N-1;i>=0;--i) {
        next.mask[i]=old.mask[i]&~(W(1)<<old.neg[i]);
        if(next.mask[i]==0)return false;
        int r=old.neg[i]-pow2[n][i];
        next.neg[i]=r<0?r+primes[i]:r;
    }
    next.v=old.v;
    next.v.set(n);
    return true;
}
W counts[201];
int low=200;
void go(const Track& a,const Track& b,const Track& c,const Track& d,int n) {
    counts[n]++;
    if(n==200) {
        for(auto x:{&a,&b,&c,&d}) {
            if(x->v.a[0]!=UINT64_MAX||x->v.a[1]!=UINT64_MAX)abort();
            int j=128;
            while(j<low&&x->v.bit(j))++j;
            if(j<low)low=j;
        }
        if(low<169)abort();
        return;
    }
    int limbs=1+n/64;
    Number y=mul(mul(a.v,c.v,limbs),mul(b.v,d.v,limbs),limbs);
    // Product equals 1 mod 2^n, hence bit n of the product is the parity.
    int odd=y.bit(n);
    Track A,B,C,D;
    int bad=(!include(a,A,n))+2*(!include(b,B,n))+4*(!include(c,C,n))+8*(!include(d,D,n));
    for(unsigned z=0;z<8;++z){
        int bits=z+8*((popcount(z)+odd)&1);
        if(bits&bad)continue;
        go(bits&1?A:a,bits&2?B:b,bits&4?C:c,bits&8?D:d,n+1);
    }
}
int main(){
    Track s{};
    s.v.a[0]=15;
    for(int i=0;i<N;i++){
        int p=primes[i],r=1;
        s.mask[i]=(W(1)<<p)-1;
        for(int v:{0,1,3,7})s.mask[i]&=~(W(1)<<((p-v%p)%p));
        s.neg[i]=(p-15%p)%p;
        // Fermat gives a starting power at any multiple of p-1.
        for(int j=240*(p-1);j>=0;--j) {
            if(j<=200)pow2[j][i]=r;
            r=(r+(r%2)*p)/2;
        }
    }
    go(s,s,s,s,4);
    W total=0;
    for(int n=4;n<=200;n++) {
        printf("%d %llu\n",n,(unsigned long long)counts[n]);
        total+=counts[n];
    }
    printf("total %llu\n",(unsigned long long)total);
    fprintf(stderr,"common low ones %d\n",low);
    return low!=169;
}
