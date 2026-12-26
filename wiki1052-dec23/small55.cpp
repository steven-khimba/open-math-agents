#include <cstdio>
#include <cstdint>
int main(){
    using U=uint64_t;
    for(int v=5;v<38;v++) {
        U step=U(1)<<(v+2),limit=U(1)<<39;
        for(U p=step+1;p<limit;p+=step){
            if(!(p%3 && p%5 && p%7 && p%11 && p%13 && p%17 && p%19)) continue;
            U x=2;
            for(int j=0;j<v;j++) x=__uint128_t(x)*x%p;
            if(x==p-1) {printf("%d %llu\n",v,(unsigned long long)p);fflush(stdout);}
        }
    }
}
