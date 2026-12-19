// Verify the necessary direct seed congruence on merged intervals.
#include <gmpxx.h>
#include <vector>
#include <iostream>
#include <algorithm>
#include <stdexcept>
using Z=mpz_class;
int main(int argc,char**argv){
    if(argc<2)return 2;
    std::vector<std::pair<Z,Z>> W;
    Z l,h;
    while(std::cin>>l>>h)W.emplace_back(l,h);
    if(W.empty()||!std::cin.eof())return 2;
    for(int i=1;i<argc;i++){
        unsigned s=std::stoul(argv[i]);
        if(s<14||s>24)return 2;
        unsigned long step=4UL<<s, stride=3*step;
        std::vector<std::pair<unsigned,unsigned>> sieve;
        for(unsigned p=5;p<5000;p+=2){
            bool prime=true;
            for(unsigned k=3;k*k<=p;k+=2)if(p%k==0){prime=false;break;}
            if(!prime)continue;
            unsigned inv=1;
            while(stride*inv%p!=1)++inv;
            sieve.emplace_back(p,inv);
        }
        unsigned long total=0,tests=0,hits=0;
        for(auto&[a,b]:W){
            Z k=(a-2)/step+1;
            k+=(step+3-mpz_fdiv_ui(k.get_mpz_t(),3))%3;
            Z q=1+k*step;
            if(q>b)continue;
            if(q<a||q%3!=2||q%step!=1||q-stride>=a)throw std::runtime_error("progression");
            while(q<=b){
                Z amount=(b-q)/stride+1;
                unsigned n=amount>262144?262144:amount.get_ui();
                std::vector<bool> composite(n);
                for(auto [p,inv]:sieve){
                    if(p>n*2+10)break;
                    unsigned start=(p-mpz_fdiv_ui(q.get_mpz_t(),p))*inv%p;
                    for(unsigned j=start;j<n;j+=p)composite[j]=true;
                }
                total+=n;
                for(unsigned j=0;j<n;j++)if(!composite[j]){
                    Z v=q+j*stride,x=2;
                    mpz_powm_ui(x.get_mpz_t(),x.get_mpz_t(),1UL<<s,v.get_mpz_t());
                    ++tests;
                    if(x==v-1){std::cout<<"hit "<<s<<" "<<v<<std::endl;++hits;}
                }
                q+=n*stride;
            }
        }
        std::cout<<"s "<<s<<" intervals "<<W.size()<<" progression "<<total<<" tests "<<tests<<" hits "<<hits<<std::endl;
    }
}
