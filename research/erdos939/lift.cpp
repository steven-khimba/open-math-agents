#include <iostream>
#include <numeric>
#include <array>
#include <vector>
#include <cassert>
using namespace std;
using Z=long long;
Z power(Z x,Z n,Z m){
 Z r=1;
 for(x%=m;n;n>>=1,x=x*x%m)if(n&1)r=r*x%m;
 return r;
}
int main(){
 int p,q,k,s,t,a,b,c;
 Z total=0;
 vector<int> L={60,180,360,720,5040};
 vector<vector<int>> mod={{},{181,37,19,27},{73,41},{241,17},{2521,1009,631,421,337,281,211,127,113,71,43,29,49}};
 for(int i=1;i<5;i++)for(int l:mod[i])for(int j=2;j<=l;j++)assert(power(j,L[i]+4,l)==power(j,4,l));
 while(cin>>q>>p>>k>>s>>t>>a>>b>>c){
  vector<array<int,3>> V={{a,b,c}};
  for(int i=1;i<5&&!V.empty();i++){
   int m=L[i-1],n=L[i]/m;
   vector<array<int,3>> U;
   for(auto r:V){
    Z X[7],Y[7],Zs[7];
    int l=mod[i][0];
    for(int j=0;j<n;j++){
     X[j]=power(2,r[0]+j*m,l);Y[j]=power(q,r[1]+j*m,l);Zs[j]=power(p,r[2]+j*m,l);
    }
    auto ok=[&](Z x,Z y,Z z,int w){
     switch(k){
      case 0:return (x+s*y+t*z)%w==0;
      case 1:return (x*y+s+t*z)%w==0;
      case 2:return (x*z+s+t*y)%w==0;
      default:return (x+s+t*y*z)%w==0;
     }
    };
    for(int u=0;u<n;u++)for(int v=0;v<n;v++)for(int w=0;w<n;w++){
     if(!ok(X[u],Y[v],Zs[w],l))continue;
     int A=r[0]+u*m,B=r[1]+v*m,C=r[2]+w*m;
     bool keep=true;
     for(int d:mod[i])if(!ok(power(2,A,d),power(q,B,d),power(p,C,d),d)){keep=false;break;}
     if(keep)U.push_back({A,B,C});
    }
   }
   V.swap(U);
  }
  for(auto r:V){total++;cout<<q<<" "<<p<<" "<<k<<" "<<s<<" "<<t<<" "<<r[0]<<" "<<r[1]<<" "<<r[2]<<"\n";}
 }
 cerr<<"survive 5040 "<<total<<"\n";
}
