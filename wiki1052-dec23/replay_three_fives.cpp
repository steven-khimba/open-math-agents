// Delete sources and sinks in rounds. Each round discards at most the two
// end steps of a surviving walk. Early stopping only keeps extra vertices.
#include <cstdio>
#include <vector>
#include <algorithm>
#include <array>
#include <cassert>
using namespace std;
using Row=array<int,2>;
int main(){
 vector<Row> graph{{0,1},{0,2},{0,-1}};
 int lost=0, caps[]={2,4,7,10,20,37,21,19,90}, level=0;
 for(int p:{7,11,13,17,19,23,29,31,37}){
  int n=graph.size()*(p-1);
  assert(n<=3000000);
  vector<Row> edges(n,{-1,-1});
  for(int v=0;v<n;v++)for(int j=0;j<2;j++){
    int u=graph[v/(p-1)][j],y=(((1+v%(p-1))<<(j?5:1))-1)%p;
    if(u>=0&&y)edges[v][j]=u*(p-1)+y-1;
  }
  vector<int> in(n),id(n,0);
  int rounds=0,live=0;
  while(rounds<caps[level]){
    fill(in.begin(),in.end(),0);
    for(int v=0;v<n;v++)if(id[v]>=0)for(int w:edges[v])if(w>=0)in[w]++;
    live=0;
    for(int v=0;v<n;v++)if(id[v]>=0) {
       int a=edges[v][0],b=edges[v][1];
       if(!in[v]||(a<0&&b<0))id[v]=-1;
       else id[v]=live++;
    }
    bool changed=false;
    for(int v=0;v<n;v++)if(id[v]>=0)for(int &w:edges[v])if(w>=0&&id[w]<0){w=-1;changed=true;}
    rounds++;
    if(!changed||!live)break;
  }
  graph.assign(live,{-1,-1});int five=0;
  for(int v=0;v<n;v++)if(id[v]>=0) for(int j=0;j<2;j++) if(edges[v][j]>=0){
   graph[id[v]][j]=id[edges[v][j]]; five+=j;
  }
  lost+=2*rounds; ++level;
  printf("%d %d %d rounds %d fives %d lost %d\n",p,n,live,rounds,five,lost);fflush(stdout);
  if(p==37)assert(!five && lost<=420);
 }
}
