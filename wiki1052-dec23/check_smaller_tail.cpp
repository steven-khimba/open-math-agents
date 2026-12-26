// Final ordinary head and all possible pure extensions.
// Input from check_smaller_frontier.py, integer intervals throughout.
#include <algorithm>
#include <array>
#include <cmath>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
#include <boost/multiprecision/cpp_int.hpp>
#ifdef NDEBUG
#error Enable assertions
#endif
using namespace std;
using boost::multiprecision::cpp_int;
using U = uint64_t;
using W = unsigned __int128;
const W unit = W(1)<<110;
const int bound = 112630000;
vector<bool> prime(bound+1,true),powerok(bound+1);
vector<unsigned> heads;
U calls=0, lines=0,starts=0;
array<U,5> tips;
int k;
void init(){
    for(U p=2;p<=bound;p++)if(prime[p]){
        if(p<=bound/p)for(U x=p*p;x<=bound;x+=p)prime[x]=false;
        for(U x=p;x<=bound;x*=p)powerok[x]=true;
    }
    for(U x=3;x<=bound;x+=2)if(x%3==1 && powerok[x])heads.push_back(x);
}
U modpow(U a,U b,U n){
    U r=1;
    while(b){
        if(b&1)r=(W(r)*a)%n;
        a=(W(a)*a)%n;
        b>>=1;
    }
    return r;
}
bool possible(U x){
    if(x<=bound)return powerok[x];
    // Composite nonheads can be squares, or odd powers of Mersenne primes.
    if(x%8==1){
        U r=U(sqrt((long double)x));
        while(W(r)*r>x)--r;
        while(W(r+1)*(r+1)<=x)++r;
        if(W(r)*r==x)return true;
    }
    if(x%8==7){
        for(int h=3;h<=21;h+=2){
            U q=(U(1)<<h)-1;
            if(x%q)continue;
            U y=x;
            while(y%q==0)y/=q;
            if(y==1)return true;
        }
    }
    if(x%5==0 || x%7==0 || x%11==0 || x%13==0 || x%17==0 || x%19==0)return false;
    return modpow(2,x-1,x)==1;
}
void visit(W lo,W hi,U last){
    if(lo>=2*unit)return;
    ++calls;
    if(hi>=2*unit-1){cerr<<"precision at "<<lines<<" "<<last<<endl;abort();}
    W cut=1+4*k*unit/(2*unit-hi-1);
    if(cut<=last)return;
    if(cut>=UINT64_MAX){cerr<<"overflow "<<lines<<" "<<last<<" "<<k<<endl;abort();}
    for(int i=0;i<k;i++){
        U x=tips[i];
        W z=W(2)*x;
        while(z<=W(last)+1)z*=2;
        for(;z<=cut+1;z*=2){
            U y=U(z-1);
            if(y%3!=1 || !possible(y))continue;
            tips[i]=y;
            visit(lo+lo/y,hi+(hi+y-1)/y,y);
        }
        tips[i]=x;
    }
}
int main(){
    init();
    cpp_int a,b;
    U lower,upper;
    int count;
    while(cin>>a>>b>>lower>>upper>>k){
        ++lines;
        assert(0<=k && k<=4 && lower>11 && a>0 && b>0 && a<2*b);
        for(int i=0;i<k;i++)cin>>tips[i];
        cin>>count;
        W lo=((a<<110)/b).convert_to<W>(),hi=lo+1;
        k++;
        auto select=[&](U y){
            assert(lower<y && y<=upper);
            if(y%3!=1 || y%2==0 || (y<=bound && !powerok[y]))return;
            ++starts;
            tips[k-1]=y;
            visit(lo+lo/y,hi+(hi+y-1)/y,y);
        };
        if(count<0){
            assert(upper<=bound);
            auto it=upper_bound(heads.begin(),heads.end(),lower);
            while(it!=heads.end() && *it<=upper)select(*it++);
        } else {
            for(int j=0;j<count;j++){U y;cin>>y;select(y);}
        }
        assert(cin);
    }
    assert(cin.eof() && calls>0 && lines==9806);
    cout<<"frontiers "<<lines<<" starts "<<starts<<" subcritical prefixes "<<calls<<endl;
}
