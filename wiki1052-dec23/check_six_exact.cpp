// Final ordinary head and all possible pure extensions.
// Input from check_smaller_frontier.py, exact rational arithmetic throughout.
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
    // A composite odd prime power under 2^64 is an h-th power
    // for some prime h below 41, since 3^41 > 2^64.
    // The upper endpoint raised to h is below 2^(64+h).
    for(unsigned h: {2,3,5,7,11,13,17,19,23,29,31,37}){
        if((U(1)<<h)>x)break;
        U l=2,r=U(1)<<((64-__builtin_clzll(x)+h-1)/h);
        while(l<=r){
            U m=(l+r)/2;
            W v=1;
            for(unsigned t=0;t<h;t++)v*=m;
            if(v==x)return true;
            if(v<x)l=m+1;else r=m-1;
        }
    }
    if(x%5==0 || x%7==0 || x%11==0 || x%13==0 || x%17==0 || x%19==0)return false;
    return modpow(2,x-1,x)==1;
}
void visit(cpp_int a,cpp_int b,U last){
    if(a>=2*b)return;
    ++calls;
    cpp_int deficit=(b<<129)-(a<<128)-a; assert(deficit>0);
    cpp_int cut=1+((b*(4*k))<<128)/deficit;
    if(cut<=last)return;
    if(cut>=UINT64_MAX-1){cerr<<"overflow "<<lines<<" "<<last<<" "<<k<<endl;abort();}
    for(int i=0;i<k;i++){
        U x=tips[i];
        W z=W(2)*x;
        while(z<=W(last)+1)z*=2;
        for(;z<=cut+1;z*=2){
            U y=U(z-1);
            if(y%3!=1 || !possible(y))continue;
            tips[i]=y;
            visit(a*(y+1),b*y,y);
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

        k++;
        auto select=[&](U y){
            assert(lower<y && y<=upper);
            if(y%3!=1 || y%2==0 || (y<=bound && !powerok[y]))return;
            ++starts;
            tips[k-1]=y;
            visit(a*(y+1),b*y,y);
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
