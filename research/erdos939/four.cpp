// Exponent projections for a support of size four.
#include <iostream>
#include <vector>
#include <numeric>
#include <array>
#include <cassert>
#include <algorithm>
using namespace std;
using Z=long long;
using V=array<int,4>;
constexpr int M=65520;
int power(Z x,int n,int m){
 Z r=1;
 for(x%=m;n;n>>=1,x=x*x%m)if(n&1)r=r*x%m;
 return r;
}
int inverse(Z a,Z m){
 Z x=1,y=0,b=m;
 while(b){Z k=a/b; a-=k*b;swap(a,b);x-=k*y;swap(x,y);}
 assert(a==1);return (x%m+m)%m;
}
struct Row{V g,e;int s,t;};
using T=array<Z,3>;
T terms(const Row& r,const V& x,int m){
 T z={1,r.s,r.t};
 for(int i=0;i<4;i++)z[r.g[i]]=z[r.g[i]]*x[i]%m;
 return z;
}
int sum(T v){return v[0]+v[1]+v[2];}
vector<Row> table[M];
V P;
vector<int>L={12,36,180,360,720,5040};
vector<vector<int>> mod={{16,9,5,7,13},{37,19,27},{181,61,31,25,11},{73,41},{241,17},{2521,1009,631,421,337,281,211,127,113,71,43,29,49}};
Z seen[6],surv[6],pairs;
V vals(const Row& r,int m){
 V x;
 for(int i=0;i<4;i++)x[i]=power(P[i],r.e[i],m);
 return x;
}
void refine(Row r,int j){
 seen[j]++;
 for(int i=1;i<4;i++){
  int l=P[i],n=(l-1)/gcd(l-1,L[j]);
  T z=terms(r,vals(r,l),l);
  int g=r.g[i];
  assert(z[g]==0);
  if(power((z[(g+1)%3]+l)%l,n,l)!=power((l-z[(g+2)%3])%l,n,l))return;
 }
 surv[j]++;
 if(j==5){
  for(int x:P)cout<<x<<" ";
  for(int x:r.g)cout<<x<<" ";
  cout<<r.s<<" "<<r.t;
  for(int x:r.e)cout<<" "<<x;
  cout<<"\n"; return;
 }
 int d=L[j],n=L[j+1]/d,l=mod[j+1][0];
 int R[4][7];
 for(int i=0;i<4;i++)for(int k=0;k<n;k++)R[i][k]=power(P[i],r.e[i]+d*k,l);
 for(int a=0;a<n;a++)for(int b=0;b<n;b++)for(int c=0;c<n;c++)for(int f=0;f<n;f++){
  if(sum(terms(r,{R[0][a],R[1][b],R[2][c],R[3][f]},l))%l)continue;
  Row u=r;V w={a,b,c,f};
  for(int i=0;i<4;i++)u.e[i]+=d*w[i];
  bool ok=true;
  for(int m:mod[j+1])if(sum(terms(u,vals(u,m),m))%m){ok=false;break;}
  if(ok)refine(u,j+1);
 }
}
int main(int argc,char**argv){
 int B=stoi(argv[1]); Z low=stoll(argv[2]);
 assert(B>=7&&B<=10000);
 for(int j=0;j<6;j++)for(int l:mod[j])for(int i=0;i<l;i++)assert(power(i,L[j]+4,l)==power(i,4,l));
 vector<int> ps;
 for(int i=3;i<=B;i+=2){
  bool ok=true;for(int a=3;a*a<=i;a+=2)if(i%a==0)ok=false;
  if(ok)ps.push_back(i);
 }
 vector<Row> patterns;
 for(int i=0;i<=1;i++)for(int j=0;j<=(i?2:1);j++)for(int k=0;k<=((i||j)?2:1);k++){
  if(!i&&!j&&!k)continue;
  for(int s:{-1,1})for(int t:{-1,1})if(s+t!=2)patterns.push_back({{0,i,j,k},{},s,t});
 }
 assert(patterns.size()==39);
 for(int q:ps)for(int p:ps)if(q<p&&p<ps.back()&&2LL*q*p*ps.back()>low){
  for(auto&v:table)v.clear();
  P={2,q,p,1};
  for(int a=4;a<16;a++)for(int b=4;b<16;b++)for(int c=4;c<16;c++){
   V X={power(2,a,M),power(q,b,M),power(p,c,M),1};
   for(Row r:patterns){
    r.e={a,b,c,4};
    T z=terms(r,X,M);int A=z[r.g[3]],B=sum(z)-A;
    A=(A+M)%M;
    int g=gcd(A,M),m=M/g;
    if(B%g)continue;
    int start=Z(inverse(A/g,m))*(((-B/g)%m+m)%m)%m;
    for(int v=start;v<M;v+=m){
     assert((Z(A)*v+B)%M==0);
     table[v].push_back(r);
    }
   }
  }
  for(int h:ps)if(h>p&&2LL*q*p*h>low){
   P[3]=h;pairs++;
   for(int f=4;f<16;f++)for(Row r:table[power(h,f,M)]){
    r.e[3]=f;
    assert(sum(terms(r,vals(r,M),M))%M==0);
    refine(r,0);
   }
  }
 }
 cerr<<"supports "<<pairs<<"\n";
 for(int j=0;j<6;j++)cerr<<L[j]<<" "<<seen[j]<<" "<<surv[j]<<"\n";
}
