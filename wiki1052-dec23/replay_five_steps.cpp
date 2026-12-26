// Independent replay. Descending order is reversed here, with earlier
// words getting zeros first. A marked prefix excludes an endpoint residue.
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <array>
using namespace std;
using U=__uint128_t;
using W=uint64_t;
constexpr int p[]={61,59,53,47,43,41,37,31,29,23,19,17,13,11,7,5,3};
constexpr int N=size(p);
struct Word {
    U v;
    W seen[N];
    int neg[N];
};
int pw[121][N];
W counts[121];
U factor;
bool push(const Word &a, Word& b,int n){
    for(int i=N-1;i>=0;i--){
        b.seen[i]=a.seen[i]|(W(1)<<a.neg[i]);
        if(b.seen[i]==(W(1)<<p[i])-1)return false;
        int x=a.neg[i]-pw[n][i];
        b.neg[i]=x<0?x+p[i]:x;
    }
    b.v=a.v+(U(1)<<n);
    return true;
}
using Row=array<const Word*,5>;
void run(const Row& r,int n){
    counts[n]++;
    if(n==120)abort();
    Word more[5];
    int options[5]={};
    for(int i=0;i<5;i++){
        // Ending in 0000 requires a one. Ending in a one gives a choice.
        int last=int((r[i]->v>>(n-4))&15);
        if(last)options[i]=1;
        if(!last||(last&8)){
            if(push(*r[i],more[i],n))options[i]|=2;
        }
        if(!options[i])return;
    }
    // Test the congruence on the *extended* words. Tied prefixes have
    // nondecreasing new bits. The unscaled test requires a zero at bit 4.
    U mask=(U(2)<<n)-1;
    auto walk=[&](auto&& self,int i,U value,Row& w,int prev)->void {
        if(i==5){
            if(((value+1)&mask)==0)run(w,n+1);
            return;
        }
        int first=i&&r[i]->v==r[i-1]->v?prev:0;
        int last=i==0&&factor==1&&n==4?0:1;
        for(int v=first;v<=last;v++)if(options[i]&(1<<v)){
            w[i]=v?&more[i]:r[i];
            self(self,i+1,value*w[i]->v,w,v);
        }
    };
    Row w;
    walk(walk,0,factor,w,0);
}
int main(){
    for(int i=0;i<N;i++){
        pw[0][i]=1;
        for(int j=1;j<=120;j++)pw[j][i]=2*pw[j-1][i]%p[i];
    }
    for(auto [b,n]:{pair{4,4},pair{8,5},pair{16,6},pair{32,7},pair{64,8},pair{0,4}}){
        factor=b?(U(1)<<b)+1:1;
        for(auto& c:counts)c=0;
        Word a{};
        a.v=(U(1)<<n)-1;
        for(int i=0;i<N;i++){
            for(int j=0;j<n;j++)a.seen[i]|=W(1)<<((p[i]+1-pw[j][i])%p[i]);
            a.neg[i]=(p[i]+1-pw[n][i])%p[i];
        }
        run({&a,&a,&a,&a,&a},n);
        for(int j=n;j<=120;j++)printf("%d %d %llu\n",b,j,(unsigned long long)counts[j]);
        fflush(stdout);
    }
}
