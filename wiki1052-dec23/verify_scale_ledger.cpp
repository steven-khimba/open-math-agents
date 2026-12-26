// See ScaleLedger.md. Exact certificate for the six active labels.
// Compile with -O3 -std=c++17 and Boost headers. No floating point.
#ifdef NDEBUG
#error Keep assertions enabled
#endif
#include <boost/multiprecision/cpp_int.hpp>
#include <algorithm>
#include <array>
#include <cstdlib>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using boost::multiprecision::cpp_rational;
using i64 = std::int64_t;
constexpr int N=128, million=1000000, INF=100000000;
enum Label { A, F, B, Z, E, Y };
constexpr int ix(int l,int p,int q,int g){ return ((l*N+p)*N+q)*N+g; }
int price[N], low[6][6][N][N], nextg[6][N][N];
bool ok[6][N][N][N];
// Upper p, q and r in units of 1/N. Express f, f', f'' in units of b/N^3.
bool pair_ok(int l,int t,int p,int q,int r){

    const i64 a=100000LL*p*N*N,b=100000LL*(2*N-p)*q*N,
              c=100000LL*(2*N-p)*(2*N-q)*r, h=99999LL*N*N*N;
    if (t==Y && l!=A) return false;
    if (t==A && l==A) return false;
    if (l==E) return t==A || t==Z || t==F;
    if (t==B) return true;
    if (t==E){
        const i64 v=200000LL*(2*N-p)*N*r;
        if(l==A||l==Y||l==Z)
            return h<=2*a+2*v || 2*h<=3*a+3*v;
        return h<=3*a+2*v || h<=2*a+3*v;
    }
    if (l==B) {
        if(t==F) return h<=3*a+4*b+c || h<=2*a+3*b+2*c;
        return h<=3*a+3*b || h<=2*a+2*b+c;
    }
    if(l==F) return h<=a+(t==F?2:1)*b+c;
    if(t==F) return (l!=Y && h<=2*a+3*b) || h<=2*a+2*b+c;
    return h<=2*a+2*b || 2*h<=3*a+2*b+c;
}
void setup(){
    // Truncate -ln(1-x) from below and use a different upper bound for ln 2.
    cpp_rational v=cpp_rational(1)/3, s=0;
    for(int k=1;k<=25;k+=2){s+=2*v/k; v/=9;}
    cpp_rational up=cpp_rational(693148)/million;
    assert(s+2*v*9/(27*8)<up);
#ifdef SAME_SERIES
    v=cpp_rational(1)/3; s=0;
    for(int k=1;k<=19;k+=2){s+=2*v/k; v/=9;}
    up=s+2*v*9/(21*8);
    const int terms=10;
#else
    const int terms=12;
#endif
    for(int p=0;p<N;p++){
        cpp_rational x=cpp_rational(p)/(2*N),term=1,y=0;
        for(int k=1;k<=terms;k++){term*=x; y+=term/k;}
        price[p]=(y*million/up).convert_to<int>();
        assert(price[p]*up<=y*million && (price[p]+1)*up>y*million);
    }
    for(int l=0;l<6;l++)for(int p=0;p<N;p++)for(int q=0;q<N;q++){
        for(int t=0;t<6;t++){
            int first=N;
            for(int r=0;r<N;r++){
                if(pair_ok(l,t,p+1,q+1,r+1)) first=std::min(first,r);
                else assert(first==N);
            }

            low[l][t][p][q]=first;
        }
        for(int g=0;g<N;g++){
            const i64 a=100000LL*(p+1)*N,b=100000LL*(2*N-p-1)*(q+1);
            const i64 deficit=100000LL*g*N-N*N;
            ok[l][p][q][g]=(l==B||l==E) || (l==F && deficit<=2*a+b)
              || ((l==A||l==Y||l==Z) && deficit<=a+b && (l!=Z || 99999LL*N*N<=2*a+b));
            if(l==E && deficit>3*b)ok[l][p][q][g]=false;
            if(l==Z && deficit>a)ok[l][p][q][g]=false;
            if (l==Y && g>p+1) ok[l][p][q][g]=false;
            if (l==E && p>0) ok[l][p][q][g]=false;
        }
    }
    // Find the last grid point no larger than the allowed lower bound.
    for(int l=0;l<6;l++)for(int p=0;p<N;p++)for(int g=0;g<N;g++){
        int lo=0;
        if(p+1!=N)for(int z=1;z<N;z++){
            bool holds;
            if(l==B||l==E) holds=2*z<=g;
            else if(l==A) holds=100000LL*z*(2*N-p-1)<=N*(100000LL*(g-p-1)-N);
            else if(l==Y) holds=z*(2*N-p-1)<=N*(2*g-p-1);
            else holds=10000000LL*z*(2*N-p-1)<=10000000LL*N*(g+N-p-1)-N*N;
            if(holds)lo=z;
        }
        nextg[l][p][g]=lo;
    }
}
void verify(){
    constexpr int target=89000, charge=123000;
    std::vector<int> V(6*N*N*N), W(V.size()), best(V.size());
    for(int iter=0;iter<90;iter++){
        // Minimise over BOTH later coordinates, without assuming monotonicity of V.
        for(int t=0;t<6;t++)for(int q=0;q<N;q++)
          for(int r=N-1;r>=0;r--)for(int g=N-1;g>=0;g--){
            int z=ix(t,q,r,g);
            best[z]=std::min({V[z],g+1<N?best[z+1]:INF,r+1<N?best[z+N]:INF});
          }
        bool done=true;
        for(int l=0;l<6;l++)for(int p=0;p<N;p++)for(int q=0;q<N;q++){
            int cost=price[p]-target+((l==B||l==E)?charge:l==Z?-charge:0);
            std::array<int,6> base{};
            for(int t=0;t<6;t++)base[t]=ix(t,q,low[l][t][p][q],0);
            for(int g=0;g<N;g++){
                int z=ix(l,p,q,g);
                W[z]=V[z];
                if(!ok[l][p][q][g]) continue;
                int a=nextg[l][p][g],m=INF;
                for(int t=0;t<6;t++){
                    // The first YF alternative depends on the lower d/b bin.
                    if(l==Y && t==F && (99999LL*N+100000LL*g)*N<=200000LL*(p+1)*N+300000LL*(2*N-p-1)*(q+1))
                        m=std::min(m,best[ix(t,q,0,a)]);
                    else if (low[l][t][p][q]<N) m=std::min(m,best[base[t]+a]);
                }
                if(V[z]>cost+m){done=false;W[z]=cost+m;}
            }
        }
        V.swap(W);
        if(done){
            int minV=*std::min_element(V.begin(),V.end());
            assert(minV>=-million && *std::max_element(V.begin(),V.end())==0);
            std::cout<<"certified "<<target<<" "<<charge
                     <<" states "<<V.size()<<" min "<<minV<<" iterations "<<iter<<std::endl;
            return;
        }
    }

    std::cerr<<"No potential found\n";
    std::exit(1);
}
int main(){
    setup();
    verify();
}
