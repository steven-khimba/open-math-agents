// Exponent sieve for primitive 4-full triples on exactly three primes.
#include <iostream>
#include <vector>
#include <numeric>
#include <array>
#include <cassert>
#include <algorithm>
using namespace std;
using Z=long long;
constexpr Z M=65520, W=6814407600LL;
Z mul(Z x,Z y,Z m){return (__int128)x*y%m;}
Z power(Z x,Z n,Z m){
 Z r=1;
 for(x%=m;n;n>>=1,x=mul(x,x,m)) if(n&1)r=mul(r,x,m);
 return r;
}
Z inverse(Z a,Z m){
 Z x=1,y=0,b=m;
 while(b){Z k=a/b; a-=k*b;swap(a,b);x-=k*y;swap(x,y);}
 assert(a==1);return (x%m+m)%m;
}
// E=2^a, Q=q^b, P=p^c. Value is A*P+B.
struct Row{int a,b,k,s,t;};
pair<Z,Z> linear(Row r,Z E,Z Q,Z m){
 switch(r.k){
 case 0:return {r.t,E+r.s*Q};
 case 1:return {r.t,mul(E,Q,m)+r.s};
 case 2:return {E,r.s+r.t*Q};
 default:return {r.t*Q,E+r.s};
 }
}
vector<Row> table[M];
Z pairs=0,base=0,hits=0,remaining=0;
int main(int argc,char**argv){
 Z bound=argc>1?stoll(argv[1]):100000000;
 Z low=argc>2?stoll(argv[2]):0;
 int N=argc>3?min<Z>(bound/6,stoll(argv[3])):bound/6;
 vector<bool> prime(N+1,true);
 for(int i=2;i<=N/i;i++)if(prime[i])for(int j=i*i;j<=N;j+=i)prime[j]=false;
 vector<int> ps;
 for(int i=3;i<=N;i+=2)if(prime[i])ps.push_back(i);
 for(int q:ps){
  if(2LL*q*q>=bound)break;
  for(auto&v:table)v.clear();
  Z Q[64],E[64];
  for(int j=4;j<64;j++){Q[j]=power(q,j,W);E[j]=power(2,j,W);}
  for(int a=4;a<16;a++)for(int b=4;b<16;b++)
   for(int k=0;k<4;k++)for(int s:{-1,1})for(int t:{-1,1}){
    if(s==1&&t==1)continue;
    Row r{a,b,k,s,t};auto [A,B]=linear(r,E[a]%M,Q[b]%M,M);
    A=(A+M)%M;
    Z g=gcd(A,M),m=M/g;
    if(B%g)continue;
    Z start=mul(inverse(A/g,m),((-B/g)%m+m)%m,m);
    // Every soluble linear congruence has exactly g roots.
    assert(start>=0&&start<m);
    for(Z i=start;i<M;i+=m){
     assert((A*i+B)%M==0);
     table[i].push_back(r);
    }
   }
  for(auto it=upper_bound(ps.begin(),ps.end(),max<Z>(q,low/(2*q)));it!=ps.end();++it){
   int p=*it;if(2LL*q*p>bound)break;
   pairs++;
   Z P[64],v=power(p,4,M);bool ready=false;
   for(int c=4;c<16;c++,v=v*p%M){
    if(table[v].empty())continue;
    if(!ready){P[4]=power(p,4,W);for(int j=5;j<64;j++)P[j]=mul(P[j-1],p,W);ready=true;}
    for(Row r:table[v]){
     base++;
     for(int a=r.a;a<64;a+=12)for(int b=r.b;b<64;b+=12){
      auto [A,B]=linear(r,E[a],Q[b],W);
      for(int h=c;h<64;h+=12)if((mul(A,P[h],W)+B)%W==0){
       hits++;
       // Necessary tests at p,q, using exponent classes mod 60.
       bool ok=true;
       for(int l:{p,q}){
        // term divisible by l vanishes. The other two may each change by a 60th power.
        Z X,Y;
        if(l==p){
         switch(r.k){
          case 0:X=power(2,a,l);Y=r.s*power(q,b,l);break;
          case 1:X=mul(power(2,a,l),power(q,b,l),l);Y=r.s;break;
          case 2:X=r.s;Y=r.t*power(q,b,l);break;
          default:X=power(2,a,l);Y=r.s;
         }
        }else{
         switch(r.k){
          case 0:X=power(2,a,l);Y=r.t*power(p,h,l);break;
          case 1:X=r.s;Y=r.t*power(p,h,l);break;
          case 2:X=mul(power(2,a,l),power(p,h,l),l);Y=r.s;break;
          default:X=power(2,a,l);Y=r.s;
         }
        }
        Z n=(l-1)/gcd(l-1,60);
        if(power((X+l)%l,n,l)!=power((l-Y)%l,n,l)){ok=false;break;}
       }
       if(ok){remaining++;cout<<q<<" "<<p<<" "<<r.k<<" "<<r.s<<" "<<r.t<<" "<<a<<" "<<b<<" "<<h<<"\n";}
      }
     }
    }
   }
  }
 }
 cerr<<"pairs "<<pairs<<" mod12 "<<base<<" mod60 "<<hits<<" surviving "<<remaining<<"\n";
}
