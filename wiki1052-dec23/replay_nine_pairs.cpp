// Reverse graph. Find maximum possible extension separately on each side.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <map>
#include <string>
#include <vector>
#ifdef NDEBUG
#error Enable assertions
#endif
using namespace std;
using Row=array<int,2>;
using Graph=vector<Row>;
Graph transpose(const Graph& g){
    Graph h(g.size(),Row{-1,-1});
    for(int i=0;i<int(g.size());i++)for(int k:{0,1}){
        int j=g[i][k];
        if(j>=0){assert(h[j][k]==-1);h[j][k]=i;}
    }
    return h;
}
// Entries initially give the number of continuations, finally zero for
// vertices with finite extension and positive for those reaching a cycle.
int peel(const Graph& g,const Graph& inv,vector<int>& depth){
    vector<unsigned char> d(g.size());
    vector<int> front;
    for(int i=0;i<int(g.size());i++){
        d[i]=(g[i][0]>=0)+(g[i][1]>=0);
        if(!d[i])front.push_back(i);
    }
    int rounds=0;
    while(front.size()){
        vector<int> next;
        for(int v:front)depth[v]=rounds+1;
        for(int v:front)for(int u:inv[v])if(u>=0){
            assert(d[u]);if(--d[u]==0)next.push_back(u);
        }
        next.swap(front);rounds++;
    }
    return rounds;
}
void run(int lo,const vector<int>& mods){
    Graph g(1,Row{0,0});
    int cost=0,extra=0;
    for(int p:mods){
        int n=g.size();
        Graph z(n*(p-1),Row{-1,-1});
        for(int r=1;r<p;r++)for(int k:{0,1}){
            int s=r+1;
            for(int j=0;j<(k?9:lo);j++)s=(s+(s%2)*p)/2;
            if(s==p)continue;
            assert(s>=1 && s<p);
            for(int i=0;i<n;i++)if(g[i][k]>=0)z[(r-1)*n+i][k]=(s-1)*n+g[i][k];
        }
        const int infinity=1000000000;
        vector<int> a(z.size(),infinity),b(z.size(),infinity);
        Graph inv=transpose(z);
        int l=peel(z,inv,a),r=peel(inv,z,b);
        int depth=0;
        vector<int> ix(z.size(),-1);
        int m=0;
        for(int i=0;i<int(z.size());i++){
            int k=min(a[i],b[i]);
            if(k==infinity)ix[i]=m++;else depth=max(depth,k);
        }
        cost+=min(2*depth,l+r);
        g.assign(m,Row{-1,-1});
        for(int i=0;i<int(z.size());i++)if(ix[i]>=0)
            for(int j:{0,1})if(z[i][j]>=0)g[ix[i]][j]=ix[z[i][j]];
        printf("%d,9 p=%d live=%d left=%d right=%d depth=%d cost=%d\n",lo,p,m,l,r,depth,cost);
    }
    // A nonconstant cycle must match a rotation of one of three words.
    // Test the translation on every rotation, in reverse order.
    map<string,int> witness={{"11111999191199919",73},{"11119",8191},{"119991199919",137}};
    map<string,int> tally;
    vector<bool> seen(g.size());
    for(int i=0;i<int(g.size());i++)if(!seen[i]){
        int v=i;string word;
        do{
            assert(!seen[v]);seen[v]=true;
            auto [x,y]=g[v];assert((x<0)!=(y<0));
            word+=x<0?'9':'1';v=x<0?y:x;
        }while(v!=i);
        if(word.find('9')==string::npos){tally["1"]++;continue;}
        int matches=0;
        for(auto [key,p]:witness){ string w=key;
            int h=w.size();
            if(word.size()%h)continue;
            reverse(w.begin(),w.end());
            for(int shift=0;shift<h;shift++){
                rotate(w.begin(),w.begin()+1,w.end());
                bool ok=true;
                for(int j=0;j<int(word.size());j++)if(word[j]!=w[j%h])ok=false;
                int a=1,b=0;
                for(char c:w){
                    b++;
                    for(int t=0;t<c-'0';t++){a=(a*(p+1)/2)%p;b=(b*(p+1)/2)%p;}
                }
                assert(a==1&&b!=0);
                if(ok){matches++;tally[to_string(p)]++;extra=max(extra,p*int(count(w.begin(),w.end(),'9')));}
            }
        }
        assert(matches==1);
    }
    for(auto [p,k]:tally)printf("period witness %s cycles %d\n",p.c_str(),k);
    printf("total %d + %d = %d\n",cost,extra,cost+extra);
    if(lo==1)assert(g.size()==660 && extra==8191 && cost<=1260);
    else assert(g.empty() && cost<=8660);
}
int main(){
    run(1,{7,11,13,19,23,29,37});
    run(5,{7,11,13,17,19,23,29,43,31,47});
}
