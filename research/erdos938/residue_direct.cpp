// Independent enumeration using truncated binomial series instead of the log derivative.
#include <algorithm>
#include <cassert>
#include <cstdio>
#include <vector>
using V=std::vector<int>;
int mod(int a){return (a%23+23)%23;}
int inv(int a){for(int i=1;i<23;i++) if(mod(a*i)==1) return i; assert(false);return 0;}
V mul(const V& a,const V& b,int len){
    V t(len);
    for(int i=0;i<int(a.size());i++)
        for(int j=0;j<int(b.size())&&i+j<len;j++) t[i+j]+=a[i]*b[j];
    for(auto& u:t)u=mod(u);
    return t;
}
int main(){
    int total=0;
    for(int n=3;n<=12;n++)for(int d=4;3*d<=4*n;d+=2){
        int f=2*n-3*d/2,hits=0;
        bool flip=f<d;
        int a=flip?f:d,b=flip?d:f;
        int exp=flip?mod(-2*inv(3)):mod(-3*inv(2));
        for(int sign:{1,-1}){
            if(!f&&sign<0)continue;
            int first=flip?sign:1,second=flip?1:sign;
            int num=1;
            for(int i=1;2*i<=a;i++)if(2*i<a||first==1)num*=23;
            for(int ix=0;ix<num;ix++){
                V A(a+1);
                int y=ix;
                A[0]=1; A[a]=mod(first);
                for(int i=1;2*i<=a;i++){
                    if(i*2==a&&first==-1)continue;
                    A[i]=y%23;y/=23;A[a-i]=mod(first*A[i]);
                }
                V U=A;U[0]=0;
                V power{1},B(n);B[0]=1;
                int c=1;
                for(int j=1;j<n;j++){
                    c=mod(c*(exp-j+1)*inv(j));
                    if(!c)break;
                    power=mul(power,U,n);
                    for(int i=j;i<n;i++)B[i]=mod(B[i]+c*power[i]);
                }
                bool valid=true;
                for(int i=0;i<n;i++){
                    if(i>b&&B[i])valid=false;
                    if(i<=b&&b-i<n&&B[i]!=mod(second*B[b-i]))valid=false;
                }
                if(!valid)continue;
                B.resize(b+1);
                for(int i=n;i<=b;i++)B[i]=mod(second*B[b-i]);
                V F=flip?A:B,D=flip?B:A,W{1};
                for(auto& C:{F,F,D,D,D}) W=mul(W,C,4*n+1);
                assert(W.back()==1&&W[0]==1);
                for(int i=1;i<n;i++)assert(!W[i]&&!W[4*n-i]);
                printf("%d %d ",n,d);
                for(auto t:F)printf("%02d",t);
                printf(" ");
                for(auto t:D)printf("%02d",t);
                puts("");
                hits++; total++;
            }
        }
        fprintf(stderr,"%d %d %d\n",n,d,hits);
    }
    fprintf(stderr,"total %d\n",total);
}
