// Independent depth-first enumeration in coordinates of the top of
// the descent. A row is (z+v)/2^h, so z cannot be -v modulo p.
#include <cstdint>
#include <numeric>
#include <cstdlib>
#include <iostream>
#include <algorithm>
using namespace std;
using W=uint64_t;
struct Coord {int v=0, pow=1; W mask=0;};
struct State {Coord s[62];};
int primes[62], n, allowed[32][62][62], levels[145], rejected;
bool single[62];
int main() {
    State root{};
    for(int p=3;p<=61;p+=2){
        int j=2;
        while(p%j)++j;
        if(j!=p)continue;
        primes[n++]=p;
        for(int z=1;z<p;z++){
            int t=z;
            for(int i=1;i<60 && t;i++) t=(2*t-1)%p;
            if(t)root.s[p].mask|=W(1)<<z;
        }
        single[p]=root.s[p].mask==2;
        for(int b:{3,7,31}){
            int r=1;
            for(int e=1;e<p;e++){
                r=r*b%p;
                if(gcd(e,p-1)==1){
                    int g=gcd(p-1,4);
                    for(int u:{1,3})if((e-u)%g==0)allowed[b][p][r]|=(u==1 ? 1 : 2);
                }
            }
        }
    }
    auto walk=[&](auto& self,const State& st,int depth)->void{
        if(depth>=143)abort();
        for(int j=depth?1:2;j<=8;j++){
            State next=st;
            int bits[3]={3,3,3};
            bool valid=true;
            for(int i=0;i<n;i++){
                int p=primes[i];
                auto& row=next.s[p];
                row.v=(row.v+row.pow)%p;
                row.pow=(row.pow<<j)%p;
                row.mask &= ~(W(1)<<((p-row.v)%p));
                if(!row.mask)valid=false;
                if(single[p]){
                    int y=0;
                    while(row.pow*y%p!=(1+row.v)%p)++y;
                    int k=0;
                    for(int b:{3,7,31})bits[k++]&=allowed[b][p][y];
                }
            }
            if(bits[0]||bits[1]||bits[2])abort();
            if(valid){
                ++levels[depth+1];
                self(self,next,depth+1);
            } else ++rejected;
        }
    };
    walk(walk,root,0);
    int total=accumulate(levels,levels+144,0);
    cout<<"valid prefixes "<<total<<", rejected extensions "<<rejected
        <<", level 142 "<<levels[142]<<", level 143 "<<levels[143]<<'\n';
    return !(total==82415 && levels[142] && !levels[143]);
}
