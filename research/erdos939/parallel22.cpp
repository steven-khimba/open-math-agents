// Second exhaustive check. Generate t^4 K, group odd numbers by residue mod 16*81,
// and check primitiveness at small primes before looking up exact candidates.
#include <algorithm>
#include <thread>
#include <atomic>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <vector>
#include <string>
using namespace std;
using U=__uint128_t;
constexpr int mod=16*81;
constexpr unsigned mask=(1u<<25)-1;
constexpr uint64_t mult=0x9e3779b97f4a7c15ULL;
struct Entry { uint64_t residue; unsigned factors; unsigned idx; };
vector<Entry> buckets[mod];
vector<U> odds,evens;
vector<unsigned> primes;
vector<uint64_t> bloom(1u<<19);
U limit;
unsigned small[]={3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97};
uint64_t key(U x){return uint64_t(x)*mult;}
void add(U x){
  if(x%2==0){
    evens.push_back(x);
    unsigned h=key(x)>>39;
    bloom[h/64]|=1ull<<(h%64);
  }else{
    unsigned support=0;
    for(unsigned j=0;j<size(small);j++)if(x%small[j]==0)support|=1u<<j;
    buckets[x%mod].push_back({key(x),support,unsigned(odds.size())});odds.push_back(x);
  }
}
void kernels(U k,size_t start){
  U bound=limit/k;
  for(U i=1;i*i*i*i<=bound;i++)add(k*i*i*i*i);
  for(size_t j=start;j<primes.size();j++){
    U p=primes[j], q=p*p*p*p*p;
    if(q>bound)break;
    for(int e=5;e<=7&&q<=bound;e++,q*=p)kernels(k*q,j+1);
  }
}
U gcd128(U a,U b){return b?gcd128(b,a%b):a;}
string decimal(U x){return x<10?to_string(int(x)):decimal(x/10)+to_string(int(x%10));}
int main(int argc,char **argv){
  if(argc!=2)return 2;
  int exponent=stoi(argv[1]);if(exponent<1||exponent>24)return 2;
  limit=1;for(int i=0;i<exponent;i++)limit*=10;
  for(unsigned i=2;i<=100000;i++){
    bool prime=true;for(unsigned p:primes){if(p*p>i)break;if(i%p==0){prime=false;break;}}
    if(prime)primes.push_back(i);
  }
  kernels(1,0);sort(evens.begin(),evens.end());
  printf("10^%d odd %zu even %zu\n",exponent,odds.size(),evens.size());fflush(stdout);
  atomic<uint64_t> total{0},hits{0},count{0};
  vector<thread> threads;
  atomic<int> next{1};
  for(int j=0;j<5;j++)threads.emplace_back([&]{
  uint64_t tested=0,passed=0,solutions=0;
  for(int r=next.fetch_add(2);r<mod;r=next.fetch_add(2))for(int s=r;s<mod;s+=2)for(int sign:{1,-1}){
    int z=r+sign*s;
    if(z%16 || (z%3==0&&z%81!=0) || (r%3==0&&s%3==0))continue;
    for(auto a:buckets[r])for(auto b:buckets[s]){
      if((r==s&&a.idx>=b.idx)||(a.factors&b.factors))continue;
      tested++;
      uint64_t h=sign==1?a.residue+b.residue:a.residue-b.residue;
      auto hit=[](uint64_t k){unsigned v=k>>39;return (bloom[v/64]>>(v%64))&1;};
      if(!hit(h)&&(sign==1||!hit(-h)))continue;
      U x=odds[a.idx],y=odds[b.idx]; if(x<y)swap(x,y);
      U d=sign==1?x+y:x-y;
      if(d>limit || (d%5==0&&d%625!=0) || (d%7==0&&d%2401!=0))continue;
      passed++;
      if(binary_search(evens.begin(),evens.end(),d)&&gcd128(x,y)==1){
        printf("primitive %s + %s = %s\n",decimal(y).c_str(),decimal(sign==1?x:d).c_str(),decimal(sign==1?d:x).c_str());
        solutions++;
      }
    }
  }
  total+=tested;hits+=passed;count+=solutions;});
  for(auto &t:threads)t.join();
  uint64_t tested=total.load(),passed=hits.load(),solutions=count.load();
  printf("after support sieve %llu exact lookups %llu primitive %llu\n",(unsigned long long)tested,(unsigned long long)passed,(unsigned long long)solutions);
}
