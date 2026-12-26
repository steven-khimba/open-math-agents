// Four words, with at most one nonfinal gap other than 1 or 5.
// Track pending gaps separately so a last marker is never charged.
#include <boost/multiprecision/cpp_int.hpp>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <cstdio>
#include <bit>
using namespace std;
using W=uint64_t;
constexpr int primes[]={3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61};
constexpr int N=size(primes);
template<class U> struct Word{
    U v{};
    W mask[N];
    int res[N],last=0,pending=0;
};
template<class U> using State=array<const Word<U>*,4>;
int powers[550][N],b,stop,code;
W counts[550],types[5];

template<class U> bool append(const Word<U>& a,int j,Word<U>& r){
    if(a.pending<0)return false;
    for(int i=0;i<N;i++){
        int v=a.res[i],p=primes[i];
        W x=a.mask[i]&~(W(1)<<v);
        if(!x)return false;
        r.mask[i]=x;
        int w=v+powers[j][i];
        r.res[i]=w>=p?w-p:w;
    }
    r.v=a.v|(U(1)<<j);
    int g=j-a.last;
    r.last=j;
    r.pending=g==1||g==5 ? 0 : (g%4==1 && (code!=257||g<=153) ? 1 : -1);
    return true;
}
template<class U> void visit(const State<U>& q,int j,int cost){
    counts[j]++;
    if(j==stop)abort();
    if constexpr(sizeof(U)>16){
        if(code==257 && j==450){
            U sum=0;
            int ones=0;
            for(auto a:q){
                U tail=(a->v>>259)&((U(1)<<154)-1);
                if(tail && (a->v&((U(1)<<413)-1))!=(U(1)<<413)-1)abort();
                ones+=tail!=0;
                sum+=1+((a->v>>225)&((U(1)<<187)-1));
            }
            if(sum!=(U(1)<<31)+(U(ones)<<187))abort();
            types[ones]++;
        }
    }
    int bad=0,eq=0,charge=0;
    Word<U> next[4];
    U prod=1+(U(1)<<b);
    for(int i=0;i<4;i++){
        prod*=q[i]->v;
        if(!append(*q[i],j,next[i]))bad|=1<<i;
        else if(q[i]->pending==1)charge|=1<<i;
        if(i&&q[i]->v==q[i-1]->v)eq|=1<<i;
    }
    int par=int((prod>>j)&1);
    for(int k=0;k<16;k++){
        if((popcount(unsigned(k))&1)!=par||(k&bad)||(k&eq&~(k<<1)))continue;
        int paid=cost+popcount(unsigned(k&charge));
        if(paid>1)continue;
        visit<U>({k&1?next:q[0],k&2?next+1:q[1],k&4?next+2:q[2],k&8?next+3:q[3]},j+1,paid);
    }
}
template<class U> void run(){
    int first=b==256?225:int(bit_width(unsigned(b)))+1;
    Word<U> a{};
    a.v=1;
    for(int i=0;i<N;i++){
        int p=primes[i];a.mask[i]=(W(1)<<p)-2;a.res[i]=1;
        powers[0][i]=1;
        for(int j=1;j<stop;j++)powers[j][i]=2*powers[j-1][i]%p;
    }
    for(int j=1;j<first;j++){Word<U> m;if(!append(a,j,m))abort();a=m;}
    visit<U>({&a,&a,&a,&a},first,0);
    for(int j=first;j<=stop;j++)printf("%d %d %llu\n",code,j,(unsigned long long)counts[j]);
    fflush(stdout);
}
int main(){
    for(int s:{4,8,16,32,64,128,256,257}){
        code=s;b=min(s,256);stop=max(122,2*b+32);
        for(auto& c:counts)c=0;
        if(stop<=128)run<__uint128_t>();
        else run<boost::multiprecision::uint1024_t>();
    }
    for(int i=0;i<=4;i++)fprintf(stderr,"%d initial runs %llu\n",i,(unsigned long long)types[i]);
}
