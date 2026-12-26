// Reverse affine graph. Each arc carries all its letters. A lifted arc
// is a partial permutation of residues. Delete one end at a time in
// synchronous rounds. Compress only vertices with one entry and one exit.
#include <algorithm>
#include <array>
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
using Byte=unsigned char;
struct Arc { int u,v,offset,length; };
struct Graph {
    int n=0, width=0;
    vector<Arc> arcs;
    vector<Byte> letters;
};
struct Bundle {
    Mask src=0,dst=0;
    int a=0,b=0,c=0,d=0;
};
struct Links {int id[2][2]={{-1,-1},{-1,-1}};};
Mask image(Mask x,int r,int s,int p){
    Mask out=0;
    while(x){
        out|=Mask(1)<<((r*countr_zero(x)+s)%p);
        x&=x-1;
    }
    return out;
}
long long losses=0;
int isolated=0,nontrivial=0;
// Return a bound for the length of walks on an isolated directed cycle.
// Starting at an arbitrary point costs less than one extra turn.
void cycle(const vector<Byte>& seq,int begin){
    isolated++;
    if(find(seq.begin()+begin,seq.end(),5)==seq.end())return;
    ++nontrivial;
    for(int q:{43,47,53,59,61}){
        Mask choices=(Mask(1)<<q)-2;
        int reps=0;
        while(choices&&reps<q){
            for(int j=begin;j<(int)seq.size();j++){
                // x -> (x+1)/2^t. Shift by one, discard zero, and halve t times.
                choices=(choices<<1)&((Mask(1)<<q)-1);
                for(int s=0;s<seq[j];s++)choices=image(choices,(q+1)/2,0,q);
            }
            reps++;
        }
        if(!choices){
            int len=int(seq.size())-begin;
            printf("mixed length %d witness %d turns %d\n",len,q,reps);
            losses+=(reps+1)*len;
            return;
        }
    }
    fprintf(stderr,"unresolved mixed cycle\n");abort();
}
Graph lift(const Graph& g,int p){
    int n=g.n,m=g.arcs.size();
    vector<Links> link(n);
    vector<Bundle> z(m);
    for(int i=0;i<m;i++){
        Arc e=g.arcs[i];
        // Current value is (x+B)/A. Eliminate x=-B whenever a letter is read.
        int A=1,B=0;
        Mask src=(Mask(1)<<p)-2;
        for(int j=e.offset;j<e.offset+e.length;j++){
            B=(B+A)%p;
            A=(A<<g.letters[j])%p;
            src&=~(Mask(1)<<((p-B)%p));
        }
        int a=1;while(a*A%p!=1)a++;
        int b=a*B%p;
        z[i]={src,image(src,a,b,p),a,b,A,(p-B)%p};
        for(int dir:{0,1}){
            auto& arr=link[dir?e.v:e.u].id[dir];
            int s=arr[0]<0?0:1;assert(arr[s]<0);arr[s]=i;
        }
    }
    printf("p %d",p);fflush(stdout);
    auto ends=[&](int i,int dir)->Mask{return i<0?0:(dir?z[i].dst:z[i].src);};
    auto cover=[&](int v,int dir){
        auto& t=link[v].id[dir];return ends(t[0],dir)|ends(t[1],dir);
    };
    losses+=2*(g.width-1);
    // Each lost entry only affects the opposite vertex on the NEXT round.
    for(int dir:{0,1}){
        vector<int> active(n),future;
        iota(active.begin(),active.end(),0);
        vector<unsigned char> queued(n);
        vector<Mask> keep(n);
        int rounds=0;
        while(!active.empty()){
            future.clear();
            for(int v:active){keep[v]=cover(v,1-dir);queued[v]=0;}
            for(int v:active){
                for(int i:link[v].id[dir])if(i>=0){
                    Bundle& w=z[i];
                    Mask lost=ends(i,dir)&~keep[v];
                    if(!lost)continue;
                    if(dir){
                        w.dst&=keep[v];w.src&=~image(lost,w.c,w.d,p);
                    }else{
                        w.src&=keep[v];w.dst&=~image(lost,w.a,w.b,p);
                    }
                    int u=dir?g.arcs[i].u:g.arcs[i].v;
                    if(!queued[u]){queued[u]=1;future.push_back(u);}
                }
            }
            if(future.empty())break;
            active.swap(future);rounds++;
        }
        losses+=1LL*rounds*g.width;
        printf(" %d",rounds);fflush(stdout);
    }
    // Locate the lift vertices with more than one live arc on some side.
    vector<Mask> junction(n);
    vector<int> block(n+1);
    for(int i=0;i<n;i++){
        assert(cover(i,0)==cover(i,1));
        for(int side:{0,1}){
            auto& t=link[i].id[side];
            junction[i]|=ends(t[0],side)&ends(t[1],side);
        }
        block[i+1]=block[i]+popcount(junction[i]);
    }
    Graph h;
    h.n=block[n];
    long long length=0,paths=h.n;
    for(int i=0;i<n;i++){
        auto& t=link[i].id[0];
        paths+=popcount(ends(t[0],0)&ends(t[1],0));
    }
    for(int i=0;i<m;i++){
        auto& w=z[i];
        assert(image(w.src,w.a,w.b,p)==w.dst);
        length+=1LL*g.arcs[i].length*popcount(w.src);
    }
    printf(" junctions %d arcs %lld letters %lld\n",h.n,paths,length);fflush(stdout);
    assert(length<750000000 && paths<30000000);
    h.letters.reserve(length);h.arcs.reserve(paths);
    auto id=[&](int u,int x){return block[u]+popcount(junction[u]&((Mask(1)<<x)-1));};
    auto follow=[&](int i,int x,bool loop){
        int u=g.arcs[i].u,base=u,y=x,begin=h.letters.size();
        for(;;){
            assert(i>=0 && (z[i].src>>x&1));
            const Arc& e=g.arcs[i];assert(e.u==u);
            z[i].src&=~(Mask(1)<<x);
            h.letters.insert(h.letters.end(),g.letters.begin()+e.offset,g.letters.begin()+e.offset+e.length);
            x=(z[i].a*x+z[i].b)%p;
            u=e.v;
            if(loop?(u==base&&x==y):bool(junction[u]>>x&1))break;
            auto& t=link[u].id[0];
            i=(ends(t[1],0)>>x&1)?t[1]:t[0];
        }
        if(loop){
            cycle(h.letters,begin);h.letters.resize(begin);
        }else{
            int k=int(h.letters.size())-begin;
            h.width=max(h.width,k);
            h.arcs.push_back({id(base,y),id(u,x),begin,k});
        }
    };
    for(int i=m-1;i>=0;i--){
        Mask bits=z[i].src&junction[g.arcs[i].u];
        for(;bits;bits&=bits-1)follow(i,countr_zero(bits),false);
    }
    assert(h.arcs.size()==size_t(paths));
    isolated=nontrivial=0;
    for(int i=0;i<m;i++)while(z[i].src)follow(i,countr_zero(z[i].src),true);
    printf("width %d isolated %d mixed %d losses %lld\n",h.width,isolated,nontrivial,losses);
    fflush(stdout);
    return h;
}
int main(){
    Graph g{1,1,{{0,0,0,1},{0,0,1,1}},{1,5}};
    for(int p:{7,11,13,17,19,23,31,29,37,41,43}){
        g=lift(g,p);
        if(!g.n)break;
    }
    assert(!g.n);
    printf("bound on five-steps %lld\n",losses);
}
