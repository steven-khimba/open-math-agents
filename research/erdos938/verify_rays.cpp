// Independent direct check of all cube indices, without the hyperbola split.
#include <cassert>
#include <cmath>
#include <cstdio>
#include <string>
#include <sstream>
#include <map>
#include <set>
#include <vector>
#include <fstream>
#include <algorithm>
#include <numeric>
#ifdef NDEBUG
#error Enable assertions
#endif
using U=unsigned long long;
using W=unsigned __int128;
W sq(U n){return W(n)*n;}
W cube(U n){return sq(n)*n;}
U floor_root(W n){
    U r=std::sqrt(double(n));
    while(sq(r)>n)--r;
    while(sq(r+1)<=n)++r;
    return r;
}
W read(const std::string&s){
    W n=0;
    for(char c:s){assert(c>='0'&&c<='9');n=10*n+(c-'0');}
    return n;
}
std::vector<W> row(std::string s){
    std::replace(s.begin(),s.end(),',',' ');
    std::istringstream in(s);
    std::string c;
    std::vector<W> out;
    while(in>>c)out.push_back(read(c));
    return out;
}
bool powerful(W n){
    for(U p=2;sq(p)<=n;p+=(p==2?1:2)){
        if(n%p)continue;
        if(n%sq(p))return false;
        while(n%p==0)n/=p;
    }
    return n==1;
}
int main(){
    std::ifstream src("triples.csv"), claimed("rays.csv"), sweep("through-zero.csv");
    std::string s;
    using Pair=std::pair<U,U>;
    std::map<Pair,std::set<U>> expected;
    while(std::getline(src,s)){
        auto z=row(s);U b=z[1],d=z[3],g=std::gcd(b,d);
        expected[{b/g,d/g}]={};
    }
    assert(expected.size()==10);
    std::getline(claimed,s);
    std::set<W> early;
    while(std::getline(claimed,s)){
        auto z=row(s);assert(z.size()==8);
        W a=z[0],b=z[1],c=z[2],d=z[3];
        U u=z[5],v=z[6],g=z[7];
        assert(a+d==b&&b+d==c&&b==W(u)*g&&d==W(v)*g);
        assert(expected.count({u,v})&&expected.at({u,v}).insert(g).second);
        assert(z[4]==W((sq(floor_root(a))==a)+(sq(floor_root(b))==b)+(sq(floor_root(c))==c)));
        if(a<=sq(123872720))early.insert(a);
    }
    assert(early.size()==35);
    while(std::getline(sweep,s)){
        auto z=row(s);assert(early.erase(z[0])==1);
        assert((sq(floor_root(z[0]))==z[0])+(sq(floor_root(z[1]))==z[1])+
          (sq(floor_root(z[2]))==z[2])==(z[0]<15344450649475200ULL));
    }
    assert(early.empty());
    // An exponent-one sieve for the multiplier, independent of square-cube enumeration.
    U limit=0;
    for(auto& [key,gs]:expected)limit=std::max(limit,(4*key.first-1)/(key.second*key.second));
    std::vector<bool> ok(limit+1,true),prime(limit+1,true);
    for(U p=2;p<=limit;++p)if(prime[p]){
        for(U j=p;j<=limit;j+=p){
            if(j>p)prime[j]=false;
            if((j/p)%p)ok[j]=false;
        }
    }
    U accepted=0,checked=0,all=0,tested=0;
    for(auto& [key,gs]:expected){
        U u=key.first,v=key.second;
        for(U g=1;sq(v)*g<4*u;++g){
            ++all;
            if(!ok[g])continue;
            W b=W(g)*u,d=W(g)*v,a=b-d,c=b+d;
            if(!(powerful(a)&&powerful(b)&&powerful(c)))continue;
            ++tested;
            bool clean=true;
            for(U t=1;cube(t)<c;++t){
                ++checked;
                W t3=cube(t);
                U y=floor_root(a/t3)+1;
                if(sq(y)*t3==b)++y;
                if(sq(y)*t3<c){clean=false;break;}
            }
            if(clean){assert(gs.erase(g)==1);++accepted;}
        }
        assert(gs.empty());
    }
    printf("scales=%llu powerful=%llu direct cube rows=%llu clean=%llu\n",all,tested,checked,accepted);
}
