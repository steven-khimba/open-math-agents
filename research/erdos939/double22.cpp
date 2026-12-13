// Exhaustive primitive 4-full a+b=c search. Compile with clang++ -O3 -std=c++17 -pthread.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <string>
#include <thread>
#include <vector>
#include <cassert>
using namespace std;
using U=__uint128_t;
string dec(U x){return x<10?to_string(int(x)):dec(x/10)+to_string(int(x%10));}
U gcd128(U a,U b){while(b){U t=a%b;a=b;b=t;}return a;}
U limit;
vector<unsigned> primes;
vector<U> all;
void generate(U n,size_t i){
  all.push_back(n);
  for(;i<primes.size();++i){
    U p=primes[i],q=p*p*p*p;
    if(q>limit/n) break;
    for(U t=n*q;t<=limit;t*=p)generate(t,i+1);
  }
}
constexpr unsigned bits=26, mask=(1u<<bits)-1;
vector<uint64_t> filter(1u<<(bits-6));
vector<U> even;
constexpr unsigned second=(1u<<24)-1;
vector<uint64_t> check(1u<<18);
unsigned key2(U x){return unsigned((x>>4)%second);}
struct Odd {U x; unsigned key,key2;};
array<vector<Odd>,16> odd;
unsigned key(U x){return unsigned((x>>4)%((1u<<bits)-1));}
struct Count{uint64_t tests=0,hits=0,exact=0,primitive=0;};
void test(const Odd &a,const Odd &b,bool sum,Count &s){
  unsigned h=sum?a.key+b.key+1:a.key+mask-b.key;
  if(h>=mask)h-=mask;
  s.tests++;
  if(!((filter[h>>6]>>(h&63))&1))return;
  unsigned v=sum?a.key2+b.key2+1:a.key2+second-b.key2;
  if(v>=second)v-=second;
  if(!((check[v>>6]>>(v&63))&1))return;
  s.hits++;
  U y=sum?a.x+b.x:a.x-b.x;
  if(y>limit||!binary_search(even.begin(),even.end(),y))return;
  s.exact++;
  if(gcd128(a.x,b.x)!=1)return;
  s.primitive++;
  cout<<"solution "<<dec(b.x)<<" + "<<dec(sum?a.x:y)<<" = "<<dec(sum?y:a.x)<<endl;
}
int main(int argc,char **argv){
  if(argc!=3)return 2;
  int k=stoi(argv[1]),threads=stoi(argv[2]);
  if(k<1||k>24||threads<1||threads>16)return 2;
  limit=1;for(int i=0;i<k;i++)limit*=10;
  vector<bool> composite(1000001);
  for(unsigned i=2;i<=1000000;i++)if(!composite[i]){
    primes.push_back(i);for(unsigned j=i+i;j<=1000000;j+=i)composite[j]=true;
  }
  generate(1,0);sort(all.begin(),all.end());
  assert(adjacent_find(all.begin(),all.end())==all.end());
  for(U x:all)if(x%2)odd[x%16].push_back({x,key(x),key2(x)});else{
    assert(x%16==0);even.push_back(x);unsigned h=key(x);filter[h>>6]|=uint64_t(1)<<(h&63);unsigned v=key2(x);check[v>>6]|=uint64_t(1)<<(v&63);
  }
  cout<<"c <= "<<dec(limit)<<" full "<<all.size()<<" even "<<even.size()<<endl;
  vector<Count> counts(threads);vector<thread> pool;
  for(int t=0;t<threads;t++)pool.emplace_back([&,t]{
    Count s;
    for(int r=1;r<16;r+=2)for(size_t i=t;i<odd[r].size();i+=threads){
      auto &a=odd[r][i];
      for(size_t j=0;j<i;j++)test(a,odd[r][j],false,s);
      if(r<8)for(auto &b:odd[16-r])test(a,b,true,s);
    }
    counts[t]=s;
  });
  for(auto &t:pool)t.join();
  Count s;for(auto &c:counts){s.tests+=c.tests;s.hits+=c.hits;s.exact+=c.exact;s.primitive+=c.primitive;}
  cout<<"pairs "<<s.tests<<" filter hits "<<s.hits<<" exact "<<s.exact<<" primitive "<<s.primitive<<endl;
}
