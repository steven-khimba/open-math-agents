// Sweep powerful numbers a^2 b^3 (b squarefree) in bounded-memory blocks.
// The last two squares above the cutoff ensure complete boundary triples.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
using U = unsigned long long;
struct Stream { U cube, a; };
int main(int argc,char**argv){
  U r=argc>1?std::strtoull(argv[1],nullptr,10):100000000;
  if(r<1||r>3000000000ULL) return 2;
  U limit=(r+2)*(r+2), bound=r*r;
  std::vector<Stream> streams;
  U B=1; while((B+1)*(B+1)*(B+1)<=limit)++B;
  std::vector<bool> sf(B+1,true);
  for(U i=2;i*i<=B;++i)for(U j=i*i;j<=B;j+=i*i)sf[j]=false;
  for(U b=1;b<=B;++b)if(sf[b])streams.push_back({b*b*b,1});
  std::vector<U> v;
  U x=0,y=0,cnt=0,ap=0;
  for(U t=0;t<r+2;t+=250000){
    U u=std::min(t+250000,r+2), end=u*u;
    v.clear();
    for(auto &s:streams){
      while(s.cube*s.a*s.a<=end){
        v.push_back(s.cube*s.a*s.a);++s.a;
      }
    }
    std::sort(v.begin(),v.end());
    for(U z:v){
      assert(y<z);
      if(z<=bound)++cnt;
      if(x && x<=bound && y-x==z-y){
        printf("%llu,%llu,%llu,%llu\n",x,y,z,y-x);++ap;
      }
      x=y;y=z;
    }
  }
  std::fprintf(stderr,"bound=%llu powerful=%llu triples=%llu\n",bound,cnt,ap);
}
