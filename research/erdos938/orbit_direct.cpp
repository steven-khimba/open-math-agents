// Verify the orbit-separation criterion over all roots of the middle coefficient.
// Field elements are a+b sqrt(nr), with a,b in F_p. Assertions must stay on.
#include <vector>
#include <cassert>
#include <cstdio>
#include <algorithm>
using namespace std;
int p,nr;
int mod(int x){ x%=p;return x<0?x+p:x;}
int power(int x,int n){int r=1;for(;n;n/=2,x=x*x%p)if(n%2)r=r*x%p;return r;}
struct K{
    int a,b;
    K(int a=0,int b=0):a(mod(a)),b(mod(b)){}
    bool nz()const{return a||b;}
    K operator+(K t)const{return K(a+t.a,b+t.b);}
    K operator-(K t)const{return K(a-t.a,b-t.b);}
    K operator*(K t)const{return K(a*t.a+nr*b*t.b,a*t.b+b*t.a);}
    K inv()const{int d=mod(a*a-nr*b*b);assert(d);int k=power(d,p-2);return K(a*k,-b*k);}
};
using V=vector<K>;
V prod(const V& a,const V& b){
    V t(a.size()+b.size()-1);
    for(int i=0;i<int(a.size());i++)for(int j=0;j<int(b.size());j++)t[i+j]=t[i+j]+a[i]*b[j];
    return t;
}
bool verify(K a){
    int h=p/2;
    V L{1};
    for(int j=0;j<h;j++)L=prod(L,V{1,a,1});
    assert(!L[h].nz());
    V U(h+1),T(h+1);
    // Expand the two sums by subtracting outer Laurent terms successively.
    V S(2*h+1),D(2*h+1);
    for(int j=1;j<=h;j++){
        S[h-j]=S[h+j]=D[h+j]=L[h+j]*K(2*j).inv();
        D[h-j]=K(0)-D[h+j];
    }
    vector<V> basis(1,V{1});
    for(int j=1;j<=h;j++)basis.push_back(prod(basis.back(),V{1,0,1}));
    for(int j=h;j>0;j--){
        U[j]=S[h+j];T[j-1]=D[h+j];
        for(int i=0;i<=2*j;i++)S[h-j+i]=S[h-j+i]-basis[j][i]*U[j];
        for(int i=0;i<=2*j-2;i++){
            K t=basis[j-1][i]*T[j-1];
            D[h-j+i+2]=D[h-j+i+2]-t;
            D[h-j+i]=D[h-j+i]+t;
        }
    }
    U[0]=S[h];S[h]=0;
    for(auto x:D)assert(!x.nz());
    for(auto x:S)assert(!x.nz());
    T.pop_back();
    V M=prod(T,V{-4,0,1});
    int n=h+1;
    K lead=M[n].inv();
    for(auto& x:M)x=x*lead;
    // Test 1,U,...,U^(n-1) independent and multiplication by U invertible
    // equivalently U,...,U^n independent.
    vector<V> rows(n,V(n));
    V r(n);r[0]=1;
    for(int i=0;i<n;i++){
        r=prod(r,U);
        for(int j=int(r.size())-1;j>=n;j--)
            for(int k=0;k<n;k++)r[j-n+k]=r[j-n+k]-M[k]*r[j];
        r.resize(n);rows[i]=r;
    }
    for(int i=0;i<n;i++){
        int j=i;while(j<n&&!rows[j][i].nz())j++;
        if(j==n)return false;
        swap(rows[i],rows[j]);
        K m=rows[i][i].inv();
        for(int t=i+1;t<n;t++){
            K c=rows[t][i]*m;
            for(int k=i+1;k<n;k++)rows[t][k]=rows[t][k]-c*rows[i][k];
        }
    }
    return true;
}
int main(){
    for(p=5;p<=251;p+=2){
        bool prime=true;for(int j=3;j*j<=p;j+=2)if(p%j==0)prime=false;
        if(!prime)continue;
        nr=2;while(power(nr,p/2)==1)nr++;
        int h=p/2;
        // Middle coefficient as a polynomial of a via trinomial recurrence
        vector<int> coeff(h+1);coeff[h]=1;
        for(int j=0;j<h/2;j++){
            int k=h-2*j;
            coeff[k-2]=coeff[k]*k%p*(k-1)%p*power((j+1)*(j+1)%p,p-2)%p;
        }
        int count=0,fail=0;
        for(int i=0;i<p;i++)for(int j=0;j<p;j++){
            K a(i,j),v;
            for(int t=h;t>=0;t--)v=v*a+K(coeff[t]);
            if(v.nz())continue;
            count++;
            if(!verify(a)){printf("failure %d %d %d\n",p,i,j);fail++;}
        }
        assert(count==h);
        printf("%d %d %d\n",p,count,fail);fflush(stdout);
    }
}
