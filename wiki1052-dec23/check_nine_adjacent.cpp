#include <cstdio>
#include <vector>
#include <algorithm>
#include <cassert>
#include <map>
#include <string>
#ifdef NDEBUG
#error Enable assertions
#endif
#include <numeric>
using namespace std;
struct Vertex {
  int back[3]={-1,-1,-1},next[3]={-1,-1,-1};
  bool dead=false;
};
void run(vector<int> primes){
    vector<Vertex> g(1);
    g[0]={{0,0,0},{0,0,0}};
    int loss=1;
    for(int q:primes){
        int n=g.size();
        assert(1LL*n*(q-1)<=50000000);
        vector<Vertex> h(n*(q-1));
        for(int i=0;i<n;i++)for(int k:{0,1,2})if(g[i].next[k]>=0){
            for(int x=1;x<q;x++){
                int y=((x<<(k==0?1:k==1?5:9))-1)%q;
                if(!y)continue;
                if(k)y=(2*y-1)%q;
                if(!y)continue;
                int u=i*(q-1)+x-1,v=g[i].next[k]*(q-1)+y-1;
                assert(h[v].back[k]<0);h[v].back[k]=u;h[u].next[k]=v;
            }
        }
        vector<int> now,later;
        auto mark=[&](int i,vector<int>& queue){
            auto& w=h[i];
            if(!w.dead && ((w.next[0]<0 && w.next[1]<0 && w.next[2]<0)||(w.back[0]<0&&w.back[1]<0 && w.back[2]<0))){
                w.dead=true;queue.push_back(i);
            }
        };
        for(int i=0;i<int(h.size());i++)mark(i,now);
        int rounds=0;
        while(!now.empty()){
            for(int i:now)for(int k:{0,1,2}){
                int a=h[i].back[k],b=h[i].next[k];
                if(a>=0){h[a].next[k]=-1;mark(a,later);}
                if(b>=0){h[b].back[k]=-1;mark(b,later);}
            }
            now.swap(later);later.clear();rounds++;
        }
        loss+=2*rounds;
        vector<int> id(h.size(),-1);g.clear();int branches=0;
        for(int i=0;i<int(h.size());i++)if(!h[i].dead){
            id[i]=g.size();g.push_back(h[i]);
            branches+=count_if(h[i].next,h[i].next+3,[](int x){return x>=0;})>1;
        }
        for(auto& u:g)for(int k:{0,1,2})if(u.next[k]>=0){
            u.next[k]=id[u.next[k]];assert(u.next[k]>=0);
        }
        printf("p=%d live=%zu branches=%d rounds=%d loss=%d\n",q,g.size(),branches,rounds,loss);fflush(stdout);
        if(!branches)break;
    }
    map<string,int> cycles;
    for(int i=0;i<int(g.size());i++)if(!g[i].dead){
        int j=i;
        string w;
        do{
            assert(!g[j].dead);
            g[j].dead=true;
            const auto& d=g[j].next;
            assert(count_if(d,d+3,[](int x){return x>=0;})==1);
            w+=(d[0]>=0?"1":d[1]>=0?"51":"91");
            j=max({d[0],d[1],d[2]});
        }while(j!=i);
        w.resize((w+w).find(w,1));
        string v=w;
        for(int k=1;k<int(w.size());k++)v=min(v,w.substr(k)+w.substr(0,k));
        cycles[v]++;
    }
    int extra=0;
    for(auto [w,count]:cycles){
        printf("count %d word %s ",count,w.c_str());
        if(w=="1"){puts("free");continue;}
        bool solved=false;
        for(int p:{31,37,41,43,47,53,59,61,71,73,89,137,8191}){
            for(int j=2;j*j<=p;j++)assert(p%j);
            int a=1,b=0;
            vector<bool> seen(p);seen[0]=true;
            for(char c:w){
                int t=c-'0';
                a=(a<<t)%p;b=((b<<t)+1)%p;
                for(int r=1;r<p;r++)if((a*r)%p==b){seen[r]=true;break;}
            }
            int times=0;
            if(find(seen.begin(),seen.end(),false)==seen.end())times=1;
            else if(a==1&&b)times=p-1;
            if(times){
                int cost=(times+1)*int(count_if(w.begin(),w.end(),[](char c){return c!='1';}));
                printf("p %d turns %d cost %d\n",p,times,cost);
                extra=max(extra,cost);solved=true;break;
            }
        }
        if(!solved)puts("unresolved");
        fflush(stdout);
        assert(solved);
    }
    printf("bound %d + %d = %d\n",loss,extra,loss+extra);
}
int main(){
    run({7,11,13,17,19,23,31,29,37});
}
