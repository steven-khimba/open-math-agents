// Track all possible current residues directly under inverse steps.
// Input consists only of a list of primes. No prefix tree is supplied.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <numeric>
#include <vector>
#ifdef NDEBUG
#error Enable assertions
#endif
using namespace std;
struct Mod {int p;array<int,3> inv;};
vector<Mod> mods;
array<int,111> counts;
using State=vector<int>; // -1 terminates each list
void walk(const State& st,int depth){
    assert(depth<110);
    if(depth)counts[depth]++;
    for(int k=depth?0:1;k<3;k++){
        State next;
        next.reserve(st.size());
        size_t j=0;
        bool live=true;
        for(auto& q:mods){
            size_t begin=next.size();
            for(;st.at(j)!=-1;j++){
                int x=st[j];
                if(x!=q.p-1)next.push_back(int((x+1LL)*q.inv[k]%q.p));
            }
            j++;
            if(next.size()==begin){live=false;break;}
            next.push_back(-1);
        }
        if(live){assert(j==st.size());walk(next,depth+1);}
    }
}
int main(){
    int p,last=0;
    State initial;
    while(scanf("%d",&p)==1){
        assert(p>last&&p<=1000000&&p>=7);
        last=p;
        for(int i=2;i*i<=p;i++)assert(p%i);
        // z -> 2z-1. Pull zero back until its first return.
        vector<unsigned char> banned(p);
        int x=0,steps=0;
        do{
            banned[x]=1;
            x=(x+1)%p;if(x%2)x+=p;x/=2;
            steps++;assert(steps<p);
        }while(x);
        assert(steps<=1000000);
        for(int y=1;y<p;y++)if(!banned[y])initial.push_back(y);
        initial.push_back(-1);
        Mod q{p,{}};
        for(int k=0;k<3;k++){
            int y=1;
            for(int j=0;j<4*k+1;j++)y=(y+(y%2)*p)/2;
            q.inv[k]=y;
        }
        mods.push_back(q);
    }
    printf("primes %zu largest %d starting residues %zu\n",mods.size(),last,initial.size()-mods.size());
    walk(initial,0);
    printf("prefix counts");
    for(int d=1;d<=110;d++)printf(" %d",counts[d]);
    int total=accumulate(counts.begin(),counts.end(),0);
    printf("\nprefix total %d first empty 110 peak %d\n",total,*max_element(counts.begin(),counts.end()));
    assert(counts[109]&&counts[110]==0&&total==32168);
}
