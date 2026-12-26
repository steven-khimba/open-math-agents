// Stage 1. Lift forward steps 1 and 5, then save the reduced graph.
// For each label, both the forward and the reverse maps are partial functions.
#include <cassert>
#ifdef NDEBUG
#error Enable assertions
#endif
#include <cstdio>
#include <vector>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <algorithm>
#include <numeric>
using namespace std;
using W=uint64_t;
struct Row {int d[2]={-1,-1};};
W table[2][2][8][256];
int p;
void init(){
 for(int t=0;t<2;t++)for(int x=1;x<p;x++){
    int y=((x<<(t?5:1))-1)%p;
    if(!y)continue;
    int a=x-1,b=y-1;
    for(int k=0;k<256;k++){
     if(k>>(a%8)&1)table[0][t][a/8][k]|=W(1)<<b;
     if(k>>(b%8)&1)table[1][t][b/8][k]|=W(1)<<a;
    }
 }
}
inline W movebits(W x,int t,int back){
 auto v=table[back][t];W z=v[0][x&255]|v[1][(x>>8)&255]|v[2][(x>>16)&255]|v[3][(x>>24)&255];
 if(p>33)z|=v[4][(x>>32)&255]|v[5][(x>>40)&255]|v[6][(x>>48)&255]|v[7][(x>>56)&255];
 return z;
}
int main(int argc,char**argv){
 vector<Row> graph(1);graph[0]={{0,0}};assert(argc==2);
 for(int prime:{7,11,13,17,19,23,29,31}){
 p=prime;for(auto& x:table)for(auto& y:x)for(auto& z:y)fill(begin(z),end(z),0);init();
 int n=graph.size();
 vector<W> mask(n,(W(1)<<(p-1))-1);
 for(int dir:{1,0}){
  // backward propagation computes vertices having a predecessor, turn
  // graph around for forward propagation.
  vector<Row> rev(n);
  for(int i=0;i<n;i++)for(int t=0;t<2;t++){int j=graph[i].d[t];if(j>=0){assert(rev[j].d[t]<0);rev[j].d[t]=i;}}
  graph.swap(rev);rev.clear();rev.shrink_to_fit();
  int r=0;
  while(true){
   bool change=false;
   for(int i=0;i<n;i++)if(mask[i]){
    W z=0;
    for(int t=0;t<2;t++){int w=graph[i].d[t];if(w>=0)z|=movebits(mask[w],t,1-dir);}
    if(mask[i]&~z){mask[i]&=z;change=true;}
   }
   if(!change)break;
   r++;
  }
  printf(" %d",r);
 }
 vector<int> idx(n+1);long long two=0,ones=0,fives=0;
 for(int i=0;i<n;i++){
   idx[i+1]=idx[i]+__builtin_popcountll(mask[i]);
   W m[2]={};
   for(int t=0;t<2;t++){int w=graph[i].d[t];if(w>=0)m[t]=movebits(mask[w],t,1)&mask[i];}
   two+=__builtin_popcountll(m[0]&m[1]);ones+=__builtin_popcountll(m[0]);fives+=__builtin_popcountll(m[1]);
 }
 printf(" p=%d n=%d both=%lld one=%lld five=%lld\n",p,idx[n],two,ones,fives);fflush(stdout);
 if(idx[n]>90000000)return 2;
 vector<Row> next(idx[n]);
 for(int i=0;i<n;i++){
    int a=idx[i];
    for(W z=mask[i];z;z&=z-1){
     int x=1+__builtin_ctzll(z);
     for(int t=0;t<2;t++){int w=graph[i].d[t];if(w<0)continue;
      int y=((x<<(t?5:1))-1)%p;
      if(y&&((mask[w]>>(y-1))&1))next[a].d[t]=idx[w]+__builtin_popcountll(mask[w]&((W(1)<<(y-1))-1));
     }
     a++;
    }
 }
 graph.swap(next);
 }
 // Keep every junction and follow its outgoing edges up to the
 // next junction. Unvisited vertices lie on isolated cycles.
 int n=graph.size();
 vector<int> idx(n,-3);
 for(auto row:graph)for(int w:row.d)if(w>=0)idx[w]++;
 int nb=0;
 for(int i=0;i<n;i++){
   if(idx[i]==-1||(graph[i].d[0]>=0&&graph[i].d[1]>=0))idx[i]=nb++;
   else if(idx[i]!=-2)abort();
 }
 FILE* out=fopen(argv[1],"wb");assert(out);
 fwrite(&nb,4,1,out);
 int count=0,maxlen=0,isolated=0,mixed=0;
 vector<unsigned char> word;
 for(int i=0;i<n;i++)if(idx[i]>=0){
   for(int t=0;t<2;t++)if(graph[i].d[t]>=0){
    int j=graph[i].d[t];word.clear();word.push_back(t?5:1);
    while(idx[j]<0){
     if(idx[j]!=-2)abort();
     idx[j]=-3;
     int u=graph[j].d[0]<0;
     word.push_back(u?5:1);j=graph[j].d[u];
    }
    int head[]={idx[i],idx[j],int(word.size())};
    fwrite(head,4,3,out);fwrite(word.data(),1,word.size(),out);
    count++;maxlen=max(maxlen,int(word.size()));
   }
 }
 for(int i=0;i<n;i++)if(idx[i]==-2){
  int j=i,t=0,h=0;
  do{if(idx[j]!=-2)abort();idx[j]=-3;t=graph[j].d[0]<0;h+=t;j=graph[j].d[t];}while(j!=i);
  isolated++;mixed+=h>0;
 }
 assert(!mixed&&nb==7500272&&count==11342555);
 assert(!ferror(out));if(fclose(out))abort();
 printf("compression nodes %d edges %d maximum %d isolated %d have 5 %d\n",nb,count,maxlen,isolated,mixed);
}
