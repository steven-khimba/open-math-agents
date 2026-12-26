// Congruence on four negative endpoints. A gap other than 1 or 5 may end
// the list of markers in each word. Use low-bit-first lexicographic order.
#include <boost/multiprecision/cpp_int.hpp>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <bit>
using namespace std;
using W=uint64_t;
using U=boost::multiprecision::uint1024_t;
constexpr int primes[]={3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61};
constexpr int N=size(primes), mx=530;
struct Word { int gap=0; U v; W mask[N]; int res[N]; };
int powers[mx][N],b,stop;
W counts[mx+1],loops;
bool append(const Word& a,int j,Word& r){
    if(a.gap<0)return false;
    for(int i=0;i<N;i++){
        int v=a.res[i],p=primes[i];
        W x=a.mask[i]&~(W(1)<<v);
        if(!x)return false;
        r.mask[i]=x;
        int w=v+powers[j][i];
        r.res[i]=w>=p?w-p:w;
    }
    r.v=a.v;bit_set(r.v,j);
    r.gap=(a.gap==0||a.gap==4)?0:-1;
    return true;
}
void visit(const array<Word,4>& q,int j) {
    counts[j]++;
    if(j==stop)abort();
    if(b==256 && j==450){
        // Delete relative position 150 after a constant interval [90,150].
        // Require also that the signed carry before the deleted bit is stable.
        constexpr int cut=225+150;
        U sum=0;
        int ones=0;
        for(auto& a:q){
            U last=(a.v>>(cut-60))&((U(1)<<61)-1);
            if(last!=0 && last!=(U(1)<<61)-1)abort();
            if(last!=0 && (a.v&((U(1)<<(cut+1))-1))!=(U(1)<<(cut+1))-1)abort();
            ones+=last!=0;
            sum+=1+((a.v>>225)&((U(1)<<150)-1));
        }
        if(sum!=(U(1)<<31)+(U(ones)<<150))abort();
        loops++;
    }
    int bad=0,eq=0;
    U prod=1+(U(1)<<b);
    array<Word,4> next;
    for(int i=0;i<4;i++){
        prod*=q[i].v;
        if(!append(q[i],j,next[i]))bad|=1<<i;
        if(i&&q[i].v==q[i-1].v)eq|=1<<i;
    }
    int par=bit_test(prod,j);
    for(int k=0;k<16;k++){
        if((popcount(unsigned(k))&1)!=par||(k&bad)||(k&eq&~(k<<1)))continue;
        array<Word,4> w;
        for(int i=0;i<4;i++){
            if(k>>i&1)w[i]=next[i];
            else {w[i]=q[i];if(w[i].gap>=0)w[i].gap++;}
        }
        visit(w,j+1);
    }
}
int main(){
    for(int scale:{4,8,16,32,64,128,256}){
        b=scale;
        int L=b==256?225:int(bit_width(unsigned(b)))+1;
        stop=max(110,2*b+18);
        for(auto& n:counts)n=0;
        Word a{};
        for(int i=0;i<N;i++){
            int p=primes[i];a.mask[i]=(W(1)<<p)-1;powers[0][i]=1;
            for(int j=1;j<mx;j++)powers[j][i]=(2*powers[j-1][i])%p;
        }
        for(int j=0;j<L;j++){Word m;if(!append(a,j,m))abort();a=m;}
        visit({a,a,a,a},L);
        for(int j=L;j<=stop;j++)printf("%d %d %llu\n",b,j,(unsigned long long)counts[j]);
        fflush(stdout);
    }
    fprintf(stderr,"stationary prefixes %llu\n",(unsigned long long)loops);
    return loops!=5063;
}
