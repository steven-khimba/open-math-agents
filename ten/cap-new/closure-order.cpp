#include <gmp.h>
#include <cassert>
#include <vector>
#include <iostream>
#include <cstdlib>
#include <algorithm>
using U = unsigned long;
static_assert(sizeof(U)>=8);
U power(U a,U b,U p){
 U v=1;
 for(;b;b>>=1,a=a*a%p) if(b&1)v=v*a%p;
 return v;
}
int main(int argc,char **argv){
 assert(argc==4);
 int bottom=atoi(argv[1]),top=atoi(argv[2]),cut=atoi(argv[3]);
 assert(bottom>=18 && top>=bottom && top<=cut-3 && cut-bottom<=50 && cut<=224);
 constexpr U lim=131072;
 std::vector<bool> sieve(lim,true);
 std::vector<U> primes;
 for(U p=2;p<lim;p++)if(sieve[p]){
   if(p>3 && (bottom>=16 || p<(1UL<<(bottom+2))))primes.push_back(p);
   for(U j=p*p;j<lim;j+=p)sieve[j]=false;
 }
 // 3 is the only repeated base. No fixed simple base admits another incoming edge.
 std::vector<bool> forbidden(lim,false);
 for(int p:{5,7,11,13,23,31,131,389,2851,101917}) forbidden[p]=true;
 for(U p:primes){
    U a=p+1;
    while(a%2==0)a/=2;
    while(a%3==0)a/=3;
    for(U d=5;d*d<=a;d+=2)if(a%d==0){
      a/=d;
      if(a%d==0||forbidden[d]){forbidden[p]=true;break;}
    }
    if(a>1 && forbidden[a])forbidden[p]=true;
 }
 mpz_t q,v,e;
 mpz_inits(q,v,e,nullptr);
 for(int t=top;t>=bottom;t--){
   U first=(t%2==0?1:2);
   U last=(1UL<<(cut-t-2))-1;
   U n=(last<first?0:(last-first)/3+1), tested=0,hits=0;
   std::vector<U> rem,blocked;
   for(U p:primes){
     U stride=power(2,t+2,p);
     U c=(stride*first+1)%p;
     U inv=power(3*stride%p,p-2,p);
     rem.push_back((p-c)*inv%p);
     blocked.push_back((p-c-1)*inv%p);
   }
   mpz_set_ui(e,1);mpz_mul_2exp(e,e,t);
   for(U start=0;start<n;){
     U len=std::min(n-start,1UL<<22);
     std::vector<unsigned char> ok(len,1);
     for(U i=0;i<primes.size();i++){
       U p=primes[i], j=(rem[i]+p-start%p)%p;
       for(;j<len;j+=p)ok[j]=0;
       if(forbidden[p])for(j=(blocked[i]+p-start%p)%p;j<len;j+=p)ok[j]=0;
     }
     for(U j=0;j<len;j++)if(ok[j]){
       U k=first+3*(start+j);
       mpz_set_ui(q,k);mpz_mul_2exp(q,q,t+2);mpz_add_ui(q,q,1);
       mpz_set_ui(v,2);mpz_powm(v,v,e,q);mpz_add_ui(v,v,1);
       ++tested;
       if(mpz_cmp(v,q)==0){ ++hits;gmp_printf("hit %d %lu %Zd\n",t,k,q); }
     }
     start+=len;
   }
   std::cout<<"height "<<t<<" eligible "<<n<<" tested "<<tested<<" hits "<<hits<<std::endl;
 }
 mpz_clears(q,v,e,nullptr);
}
