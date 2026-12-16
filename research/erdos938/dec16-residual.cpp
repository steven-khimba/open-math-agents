// Fast residual enumeration for one 23-adic cover degree.
// Usage: dec16-residual N [D [SHARD SHARDS]].
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <vector>
using V=std::vector<int>;
constexpr int P=23;
constexpr int MAX_DEGREE=4*P;
int mod(long long a){return int((a%P+P)%P);}
int inv(int a){for(int i=1;i<P;i++) if(mod(a*i)==1) return i; assert(false);return 0;}
V mul(const V& a,const V& b,int len){
    V t(len);
    for(int i=0;i<int(a.size());i++)
        for(int j=0;j<int(b.size())&&i+j<len;j++) t[i+j]+=a[i]*b[j];
    for(auto& u:t)u=mod(u);
    return t;
}
int main(int argc,char** argv){
    if(argc<2||argc>5){std::fprintf(stderr,"usage: %s N [D [SHARD SHARDS]]\n",argv[0]);return 2;}
    int n=std::atoi(argv[1]),only=argc==3?std::atoi(argv[2]):-1,total=0;
    if(argc>=3)only=std::atoi(argv[2]);
    int shard=argc>=4?std::atoi(argv[3]):0,shards=argc>=5?std::atoi(argv[4]):1;
    assert(shards>=1&&shard>=0&&shard<shards);
    assert(2<=n&&n<P);
    for(int d=4;3*d<=4*n;d+=2){
        if(only>=0&&d!=only)continue;
        int f=2*n-3*d/2,hits=0;
        for(int sign:{1,-1}){
            if(!f&&sign<0)continue;
            // Choose the factor with fewer free reciprocal coefficients.  A
            // negative-sign even factor has a forced zero middle coefficient.
            bool flip=(f/2-(f%2==0&&sign==-1))<d/2;
            int a=flip?f:d,b=flip?d:f;
            int first=flip?sign:1,second=flip?1:sign;
            int p=flip?2:3,q=flip?3:2;
            int weight[P][P]{};
            for(int k=1;k<n;k++)for(int j=1;j<=std::min(k,a);j++)
                weight[k][j]=mod((q*(k-j)+p*j)*inv(mod(-q*k)));
            V free_indices;
            for(int i=1;2*i<=a;i++)if(2*i<a||first==1)free_indices.push_back(i);
            // Reversal conditions below twice the smaller unknown index are
            // affine jointly in the final two free coefficients.
            int last=free_indices.empty()?-1:free_indices.back();
            int penultimate=free_indices.size()<2?-1:free_indices[free_indices.size()-2];
            V conditions;
            for(int k=(b+1)/2;k<n&&k<=b;k++){
                if(2*k==b&&second==1)continue;
                if(penultimate>0&&k<2*penultimate)conditions.push_back(k);
            }
            bool prune2=penultimate>0&&!conditions.empty();
            int k0=-1;
            if(!prune2)for(int k=(b+1)/2;k<n&&k<=b;k++){
                if(2*k==b&&second==1)continue;
                k0=k;break;
            }
            bool prune1=!prune2&&last>0&&k0>=0&&k0<2*last;
            bool prune_quadratic=!prune2&&!prune1&&last>0&&k0>=0&&k0<3*last;
            int removed=prune2?2:((prune1||prune_quadratic)?1:0);
            long long prefixes=1;
            for(int i=0;i<int(free_indices.size())-removed;i++)prefixes*=P;

            for(long long ix=shard;ix<prefixes;ix+=shards){
                std::array<int,MAX_DEGREE> A{}; long long y=ix;
                A[0]=1; A[a]=mod(first);
                int assigned=int(free_indices.size())-removed;
                for(int u=0;u<assigned;u++){
                    int i=free_indices[u],value=int(y%P);y/=P;
                    A[i]=value;A[a-i]=mod(first*value);
                }

                std::vector<std::array<int,2>> candidates;
                if(prune2){
                    int maxk=conditions.back();
                    auto errors_at=[&](int x,int yvalue){
                        A[penultimate]=x;A[a-penultimate]=mod(first*x);
                        A[last]=yvalue;A[a-last]=mod(first*yvalue);
                        std::array<int,MAX_DEGREE> B{};B[0]=1;
                        for(int k=1;k<=maxk;k++){
                            int v=0;
                            for(int j=1;j<=std::min(k,a);j++)v+=weight[k][j]*A[j]*B[k-j];
                            B[k]=mod(v);
                        }
                        V out;
                        for(int k:conditions)out.push_back(2*k==b?B[k]:mod(B[k]-second*B[b-k]));
                        return out;
                    };
                    V e00=errors_at(0,0),e10=errors_at(1,0),e01=errors_at(0,1);
                    V ca(e00.size()),cb(e00.size()),rhs(e00.size());
                    for(int r=0;r<int(e00.size());r++){
                        ca[r]=mod(e10[r]-e00[r]);cb[r]=mod(e01[r]-e00[r]);rhs[r]=mod(-e00[r]);
                    }
                    int r1=-1,r2=-1;
                    for(int r=0;r<int(e00.size())&&r2<0;r++)for(int s=r+1;s<int(e00.size());s++)
                        if(mod(ca[r]*cb[s]-ca[s]*cb[r])){r1=r;r2=s;break;}
                    auto keep=[&](int x,int yv){
                        for(int r=0;r<int(e00.size());r++)if(mod(ca[r]*x+cb[r]*yv-rhs[r]))return;
                        candidates.push_back({x,yv});
                    };
                    if(r2>=0){
                        int det=mod(ca[r1]*cb[r2]-ca[r2]*cb[r1]);
                        int x=mod((rhs[r1]*cb[r2]-rhs[r2]*cb[r1])*inv(det));
                        int yv=mod((ca[r1]*rhs[r2]-ca[r2]*rhs[r1])*inv(det));
                        keep(x,yv);
                    }else{
                        int r=0;while(r<int(e00.size())&&!ca[r]&&!cb[r])r++;
                        if(r==int(e00.size())){
                            bool okay=std::all_of(rhs.begin(),rhs.end(),[](int x){return x==0;});
                            if(okay)for(int x=0;x<P;x++)for(int yv=0;yv<P;yv++)keep(x,yv);
                        }else if(cb[r]){
                            for(int x=0;x<P;x++)keep(x,mod((rhs[r]-ca[r]*x)*inv(cb[r])));
                        }else{
                            int x=mod(rhs[r]*inv(ca[r]));for(int yv=0;yv<P;yv++)keep(x,yv);
                        }
                    }
                }else if(prune1||prune_quadratic){
                    auto error_at=[&](int value){
                        A[last]=value;A[a-last]=mod(first*value);
                        std::array<int,MAX_DEGREE> B{};B[0]=1;
                        for(int k=1;k<=k0;k++){
                            int v=0;
                            for(int j=1;j<=std::min(k,a);j++)
                                v+=weight[k][j]*A[j]*B[k-j];
                            B[k]=mod(v);
                        }
                        if(2*k0==b)return B[k0]; // only reached for sign -1
                        return mod(B[k0]-second*B[b-k0]);
                    };
                    int e0=error_at(0),e1=error_at(1);
                    if(prune1){
                        int slope=mod(e1-e0);
                        if(slope)candidates.push_back({mod(-e0*inv(slope)),0});
                        else if(!e0)for(int value=0;value<P;value++)candidates.push_back({value,0});
                    }else{
                        int e2=error_at(2);
                        int quadratic=mod((e2-2*e1+e0)*inv(2));
                        int linear=mod(e1-e0-quadratic);
                        for(int value=0;value<P;value++)
                            if(!mod(quadratic*value*value+linear*value+e0))
                                candidates.push_back({value,0});
                    }
                }else{
                    candidates.push_back({0,0});
                }

                for(auto candidate:candidates){
                    if(prune2){
                        A[penultimate]=candidate[0];A[a-penultimate]=mod(first*candidate[0]);
                        A[last]=candidate[1];A[a-last]=mod(first*candidate[1]);
                    }else if(prune1||prune_quadratic){
                        A[last]=candidate[0];A[a-last]=mod(first*candidate[0]);
                    }
                    std::array<int,MAX_DEGREE> B{};B[0]=1;
                    bool valid=true;
                    for(int k=1;k<n;k++){
                        int v=0;
                        for(int j=1;j<=std::min(k,a);j++)
                            v+=weight[k][j]*A[j]*B[k-j];
                        B[k]=v=mod(v);
                        if(k>b&&v){valid=false;break;}
                        if(2*k>=b&&k<=b){
                            int reflected=2*k>b?B[b-k]:v;
                            if(v!=mod(second*reflected)){valid=false;break;}
                        }
                    }
                    if(!valid)continue;
                    for(int i=n;i<=b;i++)B[i]=mod(second*B[b-i]);
                    V Av(A.begin(),A.begin()+a+1),Bv(B.begin(),B.begin()+b+1);
                    V F=flip?Av:Bv,D=flip?Bv:Av,W{1};
                    for(const auto& C:{F,F,D,D,D}) W=mul(W,C,4*n+1);
                    assert(W.back()==1&&W[0]==1);
                    for(int i=1;i<n;i++)assert(!W[i]&&!W[4*n-i]);
                    std::printf("pair %d %d ",n,d);
                    for(auto t:F)std::printf("%02d",t);
                    std::printf(" ");
                    for(auto t:D)std::printf("%02d",t);
                    std::puts("");
                    hits++; total++;
                }
            }
        }
        std::printf("count %d %d %d\n",n,d,hits);
        std::fflush(stdout);
    }
    std::printf("total %d %d\n",n,total);
}
