#include <iostream>
#include <vector>
#include <cstdint>
#include <algorithm>
using namespace std;
using U=uint64_t;
constexpr U B=20000000000ULL,Q=1000000000000000ULL;
U power(U a,U b,U p){
 U t=1;
 for(;b;b>>=1,a=(__uint128_t)a*a%p) if(b&1)t=(__uint128_t)t*a%p;
 return t;
}
int main(){
 vector<U> primes;
 for(U i=5;i*i<B;i+=2){
  if(i%3==0)continue;
  bool prime=true;
  for(U q:primes){if(q*q>i)break;if(i%q==0){prime=false;break;}}
  if(prime)primes.push_back(i);
 }
 U sum=0,count=0;
 constexpr U block=1<<20;
 vector<unsigned char> bad(block);
 for(U l=1;12*l+1<B;l+=block){
  fill(bad.begin(),bad.end(),0);
  for(U q:primes)for(U a:{6,12}){
   U k=1;while((k*q-1)%a)++k;
   U t=(k*q-1)/a;
   if(k==1)t+=q;
   if(t<l)t+=((l-t+q-1)/q)*q;
   for(;t<l+block;t+=q)bad[t-l]=1;
  }
  for(U i=0;i<block;i++)if(!bad[i]){
   U p=12*(l+i)+1;
   if(p>=B||p==13||p==61)continue;
   U d=p-1;while(!(d&1))d/=2;
   if(power(2,d,p)==1)continue;
   ++count;sum+=(Q+p-1)/p;
  }
  if(l<=2000000000/12&&l+block>2000000000/12)cerr<<count<<" at "<<12*(l+block)+1<<endl;
 }
 cout<<"cutoff "<<B<<" count "<<count<<" reciprocal upper numerator "<<sum<<" denominator "<<Q<<endl;
}
