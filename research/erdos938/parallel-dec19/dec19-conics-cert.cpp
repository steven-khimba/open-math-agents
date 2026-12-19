#include <cassert>
#include <cmath>
#include <iostream>
#include <sstream>
#include <string>
using namespace std;
using Z=__uint128_t;
Z parse(string s){Z x=0;for(char c:s){assert(c>='0' && c<='9'); x=x*10+c-'0';}return x;}
Z sq(Z x){return x*x;}
Z cube(Z x){return x*x*x;}
int main(){
 string line;getline(cin,line);
 while(getline(cin,line)){
  istringstream row(line);
  string r,xs,ds,b,a,h,c,block;
  row>>r>>xs>>ds>>b>>a>>h>>c>>block;
  if(block!="0" || xs.size()>20)continue;
  Z x=parse(xs),d=parse(ds);assert(x<=(Z)14000000000000000000ULL && d<2*x-1);
  Z M=sq(x),L=M-d,U=M+d-1;
  Z P=cube(parse(b))*sq(parse(a)),Q=cube(parse(h))*sq(parse(c));
  assert(min(P,Q)==L && max(P,Q)==U+1);
  unsigned long k=powl((long double)U,0.2L);
  while(cube(k)*sq(k)>U)--k;
  while(cube(k+1)*sq(k+1)<=U)++k;
  bool clean=true;
  for(unsigned long i=1;i<=k && clean;i++){
   Z v=U/cube(i),t=(Z)sqrtl((long double)v);
   while(sq(t)>v)--t;
   while(sq(t+1)<=v)++t;
   if(sq(t)*cube(i)==M)--t;
   if(sq(t)*cube(i)>L){cout<<"hit b="<<i<<" ";clean=false;}
  }
  for(unsigned long i=1;i<=k && clean;i++){
   Z v=U/sq(i),t=(Z)cbrtl((long double)v);
   while(cube(t)>v)--t;
   while(cube(t+1)<=v)++t;
   if(cube(t)*sq(i)==M)--t;
   if(cube(t)*sq(i)>L){cout<<"hit a="<<i<<" ";clean=false;}
  }
  cout<<(clean?"CLEAN":"BLOCKED")<<" X="<<xs<<" d="<<ds<<" cores="<<b<<","<<h<<" K="<<k<<endl;
 }
}
