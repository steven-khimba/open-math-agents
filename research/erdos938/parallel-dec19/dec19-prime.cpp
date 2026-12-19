// D=23. Exact floor test of every squarefree core up to cutoff, stopping at first hit.
#include <gmpxx.h>
#include <cassert>
#include <iostream>
#include <vector>
#include <cstdlib>
using namespace std;
bool prime(int n){ for(int p=2;p*p<=n;++p)if(n%p==0)return false; return n>=2; }
int main(int argc,char** argv){
 if(argc!=4)return 1;
 int low=atoi(argv[1]), high=atoi(argv[2]), cap=atoi(argv[3]);
 assert(low>=1 && high>=low && high<=100000 && cap>=2 && cap<=2000000 && sizeof(unsigned long)>=8);
 vector<bool> ok(cap+1,true);
 for(int p=2;p*p<=cap;p++)for(int k=p*p;k<=cap;k+=p*p)ok[k]=false;
 mpz_class x=5,y=1,q,t,l,r;
 cout<<"j,group,first_b_or_zero,side,bits,cap"<<endl;
 for(int n=1;n<=23*high;n+=2){
  if(n%23==0){
   int j=n/23;
   if(j>=low && j%7 && j%15){
    assert(y%23==0 && x*x-23*y*y==2);
    r=x*x-3; l=(x-2)*(x-2);
    int hit=0,side=0;
    for(unsigned long b=2;b<=(unsigned)cap;++b)if(ok[b]){
     unsigned long c=b*b*b;
     mpz_fdiv_q_ui(q.get_mpz_t(),r.get_mpz_t(),c);
     mpz_sqrt(q.get_mpz_t(),q.get_mpz_t());
     t=q*q*c;
     if(t>l){
      assert(t<=r && t!=(x-1)*(x-1));
      hit=b; side=t>(x-1)*(x-1)?1:-1; break;
     }
    }
    cout<<j<<","<<(j==1?"seed":prime(j)?"prime":"control")<<","<<hit<<","<<side<<","<<mpz_sizeinbase(x.get_mpz_t(),2)<<","<<cap<<endl;
   }
  }
  t=24*x+115*y; y=5*x+24*y; swap(x,t);
 }
}
