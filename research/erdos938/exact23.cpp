// Exhaustive check of the D=23 candidate reported by Wouter van Doorn.
// Unsigned 128-bit arithmetic only. Compile without -DNDEBUG.
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <string>
#ifdef NDEBUG
#error Assertions required
#endif
using U = unsigned long long;
using W = unsigned __int128;
constexpr U target=15191131279719638885ULL;
constexpr U cap=6500000000000ULL;
constexpr W sq(U t) { return W(t)*t; }
constexpr W cb(U t) { return sq(t)*t; }
static_assert(sq(cap) <= ~W(0)/cap && cb(cap)>sq(target));
std::string str(W n){
    std::string s;
    do { s+=char('0'+n%10); n/=10; }while(n);
    std::reverse(s.begin(),s.end());
    return s;
}
template<W (*power)(U)> U root(W n, U upper){
    U a=0,b=upper;
    assert(power(b)>n);
    while(b-a>1){
        U m=a+(b-a)/2;
        if(power(m)<=n) a=m;
        else b=m;
    }
    assert(power(a)<=n && power(a+1)>n);
    return a;
}
int main(int argc,char**argv){
    const U x=argc>1?std::strtoull(argv[1],nullptr,10):target;
    assert(x>=4 && x<=target);
    const W first=sq(x-2),mid=sq(x-1),last=sq(x)-2;
    assert(mid-first==last-mid);
    const W high=last-1;
    U split=0;
    while(cb(split+1)<=high/sq(split+1)) ++split;
    assert(cb(split)<=high/sq(split) && cb(split+1)>high/sq(split+1));
    std::printf("x=%llu first=%s middle=%s last=%s step=%s\n",x,str(first).c_str(),
        str(mid).c_str(),str(last).c_str(),str(last-mid).c_str());
    std::printf("split=%llu\n",split);
    if(x==target){
        U y=root<sq>(last/cb(23),x);
        assert(sq(y)*cb(23)==last);
        std::printf("last=23^3 * %llu^2\n",y);
    }
    U hits=0,others=0;
    auto check=[&](U a,U b){
        W q=sq(a)*cb(b); // callers establish q<=high
        assert(first<q && q<last);
        ++hits; if(q!=mid) ++others;
        std::printf("inside a=%llu b=%llu q=%s\n",a,b,str(q).c_str());
    };
    U amax=x;
    for(U b=1;b<=split;++b){
        W cube=cb(b);
        U a=root<sq>(high/cube,amax);
        amax=a+1; // next quotient cannot increase
        while(a && sq(a)*cube>first) {check(a,b); --a;}
    }
    U bmax=cap;
    for(U a=1;a<=split;++a){
        W square=sq(a);
        U b=root<cb>(high/square,bmax);
        bmax=b+1;
        while(b>split && cb(b)*square>first) {check(a,b); --b;}
    }
    std::printf("rows=%llu representations=%llu unwanted=%llu\n",2*split,hits,others);
    if(x==target) assert(hits>0 && others==0);
}
