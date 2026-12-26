// Track current residues instead of the starting value.
// Intersect allowed exponent classes modulo a common period.
#include <bit>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <numeric>
#include <vector>
#ifdef NDEBUG
#error Enable assertions
#endif
using namespace std;
using Mask=uint64_t;
struct Mod {int p; Mask by_exp[62]={};};
using State=vector<Mask>;
vector<Mod> mods;
int cnt[144];
void walk(const State& st,int depth){
    assert(depth<143);
    if(depth)cnt[depth]++;
    for(int t=depth?1:2;t<=8;t++){
        Mask exps=~Mask(0);
        State next;
        for(size_t i=0;i<mods.size();i++){
            int p=mods[i].p;
            Mask a=0;
            for(Mask u=st[i];u;u&=u-1){
                int y=(countr_zero(u)+1)%p;
                if(!y)continue;
                for(int j=0;j<t;j++)y=(y+(y%2)*p)/2;
                a|=Mask(1)<<y;
            }
            if(!a)break;
            Mask possible=0;
            for(Mask u=a;u;u&=u-1)possible|=mods[i].by_exp[countr_zero(u)];
            exps&=possible;
            next.push_back(a);
        }
        if(next.size()==st.size()){
            assert(exps==0);
            walk(next,depth+1);
        }
    }
}
int main(){
    State start;
    for(int p=3;p<=61;p+=2){
        int i=2;while(p%i)i++;
        if(i<p)continue;
        Mod q{p};
        Mask s=0;
        for(int z=1;z<p;z++){
            int x=z;
            for(int j=0;j<60&&x;j++)x=(2*x-1)%p;
            if(x)s|=Mask(1)<<z;
        }
        int x=1;
        for(int e=1;e<=p-1;e++){
            x=2*x%p;
            if(gcd(e,p-1)!=1)continue;
            for(int r=1;r<60;r++)if(gcd(r,60)==1&&(e-r)%gcd(60,p-1)==0)
                q.by_exp[x-1]|=Mask(1)<<r;
        }
        mods.push_back(q);
        start.push_back(s);
    }
    walk(start,0);
    for(int j=1;j<=143;j++)printf("%d %d\n",j,cnt[j]);
    assert(cnt[142]&&accumulate(cnt,cnt+144,0)==82415);
}
