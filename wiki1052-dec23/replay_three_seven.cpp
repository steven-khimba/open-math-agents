// Reverse walk on all nonzero residue vectors simultaneously.
// Delete vertices lacking an outgoing or incoming edge, in parallel rounds.
#include <cstdint>
#include <cstdio>
#include <algorithm>
#include <vector>
#include <array>
#include <cassert>
#include <string>
#ifdef NDEBUG
#error Enable assertions
#endif
using namespace std;
constexpr array ps{7,11,13,17,19};
constexpr int n=6*10*12*16*18;
int main(){
    vector<array<int,2>> next(n);
    for(int i=0;i<n;i++)for(int k=0;k<2;k++){
        int id=i,scale=1,out=0;
        for(int p:ps){
            int x=id%(p-1)+1;id/=p-1;
            int y=(x+1)%p;
            for(int j=0;j<3+4*k;j++)y=(y+(y%2)*p)/2;
            if(!y){out=-1;break;}
            out+=scale*(y-1);scale*=p-1;
        }
        next[i][k]=out;
    }
    vector<bool> live(n,true),in(n),out(n);
    int rounds=0;
    for(;;){
        fill(in.begin(),in.end(),false);fill(out.begin(),out.end(),false);
        for(int i=0;i<n;i++)if(live[i])for(int j:next[i])if(j>=0&&live[j])out[i]=in[j]=true;
        int lost=0;
        for(int i=0;i<n;i++)if(live[i]&&!(in[i]&&out[i])){live[i]=false;lost++;}
        if(!lost)break;
        rounds++;
    }
    int mixed=0,total=0;
    vector<bool> seen(n,false);
    for(int i=0;i<n;i++)if(live[i]&&!seen[i]){
        int j=i;string word;
        do{
            assert(!seen[j]);seen[j]=true;
            int a=next[j][0],b=next[j][1];
            bool u=a>=0&&live[a],v=b>=0&&live[b];
            assert(u!=v);word+=u?'3':'7';j=u?a:b;
        }while(j!=i);
        if(word.find('3')!=string::npos){
            assert(word=="337"||word=="373"||word=="733");mixed++;
        }
        printf("cycle %s\n",word.c_str());
        total+=word.size();
    }
    printf("states %d rounds %d core %d\n",n,rounds,total);
    assert(mixed==1&&total==39&&rounds<=183);
}
