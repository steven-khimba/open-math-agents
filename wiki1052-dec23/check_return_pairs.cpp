#include <iostream>
#include <vector>
#include <cstdint>
using namespace std;
using U=uint64_t;
constexpr U B=2000000000, Q=1000000000000000ULL;
U power(U a,U b,U p){
 U t=1;
 for(;b;b>>=1,a=a*a%p) if(b&1)t=t*a%p;
 return t;
}
int main(){
 vector<bool> composite(B/2);
 for(U i=3;i*i<B;i+=2)if(!composite[i/2])
  for(U j=i*i;j<B;j+=2*i)composite[j/2]=true;
 U sum=0,count=0;
 for(U r=3;2*r-1<B;r+=2){
  U p=2*r-1;
  if(composite[r/2]||composite[p/2]||r==3||r==7||r==31)continue;
  U d=p-1;while(!(d&1))d/=2;
  if(power(2,d,p)==1)continue;
  ++count;sum+=(Q+p-1)/p;
 }
 cout<<"cutoff "<<B<<" count "<<count<<" reciprocal upper numerator "<<sum<<" denominator "<<Q<<endl;
}
