// Stage 2. Lift complete chains by their affine maps and delete
// residues lacking either an incoming or outgoing arc.
#ifdef NDEBUG
#error Enable assertions
#endif
#include <cstdio>
#include <vector>
#include <cstdint>
#include <cstdlib>
#include <algorithm>
#include <numeric>
#include <array>
#include <cassert>
#include <sys/mman.h>
#include <sys/stat.h>
#include <fcntl.h>
#include <cstring>
using namespace std;
using W=uint64_t;
struct Node {int in[2]={},out[2]={};};
struct Edge {W left,right;int l,r;unsigned pos;unsigned char a,b,c,d;};
int p;
int val(int x,int a,int b){return (a*x+b)%p;}
W sub(W z,int a,int b){
 W y=0;
 for(;z;z&=z-1)y|=W(1)<<val(__builtin_ctzll(z),a,b);
 return y;
}
int main(int argc,char**argv){
 assert(argc==4);p=atoi(argv[2]);assert(p==37||p==41||p==43);
 if(p>63)abort();
 int fd=open(argv[1],O_RDONLY);struct stat st{};if(fd<0||fstat(fd,&st))abort();assert(st.st_size>=4&&st.st_size<1000000000);
 unsigned char* data=(unsigned char*)mmap(nullptr,st.st_size,PROT_READ,MAP_PRIVATE,fd,0);
 assert(data!=MAP_FAILED);int n;memcpy(&n,data,4);assert(n>0&&n<=11000000);
 vector<Node> nodes(n);
 vector<Edge> edges;edges.reserve(2*n+1);edges.push_back({});
 int inv[64]={};
 for(int i=1;i<p;i++)for(int j=1;j<p;j++)if(i*j%p==1)inv[i]=j;
 W whole=(W(1)<<p)-2;
 auto add=[](int* a,int x){int k=a[0]!=0;assert(!a[k]);a[k]=x;};
 for(unsigned pos=4;pos<st.st_size;){
  assert(pos+12<=st.st_size);int h[3];memcpy(h,data+pos,12);pos+=12;
  int i=h[0],j=h[1],s=h[2];assert(i>=0&&i<n&&j>=0&&j<n&&s>0&&s<=st.st_size-pos);
  int a=1,b=0,c=1,d=0;
  W x=whole;
  for(int r=0;r<s;r++){
   assert(data[pos+r]==1||data[pos+r]==5);int u=1<<data[pos+r];
   a=u*a%p;b=(u*b+p-1)%p;c=inv[a];d=(p-b)*c%p;
   x&=~(W(1)<<d);
  }
  if(x){
   int id=edges.size();
   add(nodes[i].out,id);add(nodes[j].in,id);
   edges.push_back({x,sub(x,a,b),i,j,pos,(unsigned char)a,(unsigned char)b,(unsigned char)c,(unsigned char)d});
  }
  pos+=s;
 }
 printf("input %d nodes %zu edges\n",n,edges.size()-1);fflush(stdout);
 vector<unsigned char> queued(n,1);
 vector<int> q(n),next; iota(q.begin(),q.end(),0);
 int rounds=0;
 auto push=[&](int i){if(!queued[i]){next.push_back(i);queued[i]=1;}};
 while(!q.empty()){
  next.clear();
  for(int i:q){
    queued[i]=0;auto& v=nodes[i];
    W in=edges[v.in[0]].right|edges[v.in[1]].right,out=edges[v.out[0]].left|edges[v.out[1]].left;
    if(in&~out)for(int e:v.in){
     auto& a=edges[e];W lost=a.right&~out;
     if(lost){a.right&=out;a.left&=~sub(lost,a.c,a.d);push(a.l);}
    }
    if(out&~in)for(int e:v.out){
     auto& a=edges[e];W lost=a.left&~in;
     if(lost){a.left&=in;a.right&=~sub(lost,a.a,a.b);push(a.r);}
    }
  }
  rounds++;q.swap(next);
  if(rounds%100==0){printf("round %d %zu\n",rounds,q.size());fflush(stdout);}
 }
 vector<int>().swap(q);vector<int>().swap(next);
 vector<W> branch(n);vector<int> idx(n+1);long long total=0,both=0,all=0;
 for(int i=0;i<n;i++){
   auto& v=nodes[i];
   W u=edges[v.in[0]].right,z=edges[v.in[1]].right,x=edges[v.out[0]].left,y=edges[v.out[1]].left;
   assert((u|z)==(x|y));
   branch[i]=(u&z)|(x&y);
   idx[i+1]=idx[i]+__builtin_popcountll(branch[i]);
   both+=__builtin_popcountll(x&y);total+=__builtin_popcountll(x|y);
 }
 for(auto& a:edges)if(a.left){
  int len;memcpy(&len,data+a.pos-4,4);
  all+=1LL*len*__builtin_popcountll(a.left);
 }
 printf("rounds %d live %lld branch %d both %lld original edges %lld\n",rounds,total,idx[n],both,all);fflush(stdout);
 assert(idx[n]<=24000000&&all<=700000000);
 auto eid=[&](int i,int x){return idx[i]+__builtin_popcountll(branch[i]&((W(1)<<x)-1));};
 FILE* out=fopen(argv[3],"wb");assert(out);
 fwrite(&idx[n],4,1,out);
 vector<unsigned char> word;int biggest=0,iso=0,mixed=0;long long pths=0;
 auto follow=[&](int e,int x,bool loop){
  int i=edges[e].l,k=i,v=x;
  word.clear();
  do{
   auto &a=edges[e];assert(e&&a.left&(W(1)<<x));a.left^=W(1)<<x;
   int size;memcpy(&size,data+a.pos-4,4);
   word.insert(word.end(),data+a.pos,data+a.pos+size);
   x=val(x,a.a,a.b);i=a.r;
   if(loop?(i==k&&x==v):bool((branch[i]>>x)&1))break;
   int t=nodes[i].out[0];
   e=((edges[t].left>>x)&1)?t:nodes[i].out[1];
  }while(true);
  if(loop){
    iso++;
    if(find(word.begin(),word.end(),5)!=word.end()){
     mixed++;
     bool killed=false;
     for(int prime:{43,47}){
        W possible=(W(1)<<prime)-2;
        int reps=0;
        while(possible&&reps<prime){
          for(int t:word){W live=0;
            for(int r=1;r<prime;r++)if(possible>>r&1)live|=W(1)<<(((r<<t)-1)%prime);
            possible=live&~W(1);
          }
          ++reps;
        }
        if(!possible){
          printf("isolated mixed %zu witness %d turns %d ",word.size(),prime,reps);
          for(int t:word)printf("%d",t);
          puts("");killed=true;break;
        }
     }
     assert(killed);
    }
  }else{
    int h[]={eid(k,v),eid(i,x),int(word.size())};
    fwrite(h,4,3,out);fwrite(word.data(),1,word.size(),out);
    biggest=max(biggest,h[2]);pths++;
  }
 };
 for(int i=0;i<n;i++)if(branch[i]){
   for(int e:nodes[i].out)for(W a=edges[e].left&branch[i];a;a&=a-1)follow(e,__builtin_ctzll(a),false);
 }
 for(int e=1;e<int(edges.size());e++)while(edges[e].left)follow(e,__builtin_ctzll(edges[e].left),true);
 printf("paths %lld maxlen %d isolated %d mixed %d\n",pths,biggest,iso,mixed);
 assert(pths==idx[n]+both);assert(!ferror(out));if(fclose(out))abort();
 if(p==43)assert(!idx[n]&&!pths);
}
