#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
#include <cassert>
int main(){
  constexpr int m=7*11*13*17*19*23;
  using u=std::uint64_t;
  std::array<std::vector<u>,4> v;
  for(auto &a:v){a.assign(m+1,1);a[m]=0;}
  std::vector<int> mark(m);
  for(int r=0;r<m;r++){
    int y=(2*r+m-1)%m;
    mark[r]=std::gcd(y,m)==1?y:m;
  }
  std::vector<u> next(m+1);
  int run=0;
  for(int i=1;i<=220;i++){
    auto &a=v[(i+3)%4],&b=v[i%4];
    bool ok=true;
    u mx=0;
    for(int r=0;r<m;r++){
      auto x=b[(16*r)%m]+a[mark[r]];
      next[r]=x;
      mx=std::max(mx,x);
      if((__uint128_t)x*37>(__uint128_t)a[r]*44)ok=false;
    }
    assert(mx<UINT64_MAX/2);
    next.swap(b);
    run=ok?run+1:0;
    if(i%20==0||ok)std::cout<<m<<" "<<i<<" "<<mx<<" "<<run<<std::endl;
    if(run>=4)return 0;
  }
  return 1;
}
