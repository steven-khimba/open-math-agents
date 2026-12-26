#include <iostream>
#include <vector>
#include <cstdint>
using namespace std;
using U=uint64_t;
constexpr U B=20000000000ULL, Q=1000000000000000ULL;
U power(U a,U b,U p){
 U t=1;
 for(;b;b>>=1,a=(__uint128_t)a*a%p) if(b&1)t=(__uint128_t)t*a%p;
 return t;
}
int main(){
 constexpr U W=1<<20;
 vector<bool> low(150000),c(W),f(2*W);
 vector<U> primes;
 for(U q=3;q*q<B;q+=2)if(!low[q]){
  primes.push_back(q);
  for(U i=q*q;i<low.size();i+=q*2)low[i]=true;
 }
 auto mark=[&](vector<bool>& v,U start){
  fill(v.begin(),v.end(),false);
  for(U q:primes){
   U j=max(q*q,(start+q-1)/q*q);
   if(!(j&1))j+=q;
   for(;j<start+2*v.size();j+=2*q)v[(j-start)/2]=true;
  }
 };
 U sum=0,count=0;
 for(U l=3;2*l-1<B;l+=2*W){
  mark(c,l);mark(f,2*l-1);
  for(U i=0;i<W;i++){
   U r=l+2*i,p=2*r-1;
   if(p>=B||c[i]||f[2*i]||r==3||r==7||r==31)continue;
  U d=p-1;while(!(d&1))d/=2;
  if(power(2,d,p)==1)continue;
  ++count;sum+=(Q+p-1)/p;
 }
 }
 cout<<"cutoff "<<B<<" count "<<count<<" reciprocal upper numerator "<<sum<<" denominator "<<Q<<endl;
}
