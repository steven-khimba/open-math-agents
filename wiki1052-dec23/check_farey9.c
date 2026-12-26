// One-sided Farey bounds, using exact GMP integers. Do not compile with NDEBUG.
#include <gmp.h>
#include <stdio.h>
#include <stdlib.h>
#include <assert.h>
#ifndef K
#define K 4253
#endif
#ifndef BITS
#define BITS 1800
#endif
#ifndef PREC
#define PREC 4240
#endif

static int possible(int p){
    for(int j=2;j*j<=p;j++) if(p%j==0) return 0;
    if(p==2) return 1;
    mpz_t s,q;
    mpz_inits(s,q,NULL);
    mpz_set_ui(s,4);
    mpz_t mod;mpz_init(mod);mpz_setbit(mod,p);mpz_sub_ui(mod,mod,1);
    for(int i=0;i<p-2;i++){
        mpz_mul(s,s,s);
        mpz_fdiv_q_2exp(q,s,p);
        mpz_fdiv_r_2exp(s,s,p);
        mpz_add(s,s,q);
        mpz_sub_ui(s,s,2);
        if(mpz_cmp(s,mod)>=0)mpz_sub(s,s,mod);
    }
    mpz_set_ui(q,0);
    mpz_setbit(q,p);
    mpz_sub_ui(q,q,1);
    int ok=mpz_divisible_p(s,q);
    mpz_clears(s,q,mod,NULL);
    return ok;
}
#include <stdint.h>
static uint64_t lead(mpz_t x,size_t shift){
    size_t i=shift/64, j=shift%64;
    uint64_t v=mpz_getlimbn(x,i)>>j;
    return j ? v | ((uint64_t)mpz_getlimbn(x,i+1)<<(64-j)) : v;
}
int main(int argc,char **argv){
    assert(GMP_NUMB_BITS==64 && argc==3);
    int id=atoi(argv[1]),stride=atoi(argv[2]);
    assert(0<=id && id<stride);
    mpz_t X,Y,L,R; mpz_inits(X,Y,L,R,NULL);
    int primes[64],n=0;
    for(int p=2;p<K;p++) if(possible(p)){assert(n<63);primes[n++]=p;printf("%d ",p);}
    printf("\nK=%d BITS=%d PREC=%d\n",K,BITS,PREC);fflush(stdout);
    mpz_t cap,l,r,x,y,tmp,z,m,prod,den,err;
    mpz_inits(cap,l,r,x,y,tmp,z,m,prod,den,err,NULL);
    mpz_setbit(cap,BITS);
    unsigned long count=1UL<<n, failed=0,steps=0;
    for(unsigned long mask=id;mask<count;mask+=stride){
        mpz_set_ui(prod,1);
        int S=0;
        for(int i=0;i<n;i++) if(mask>>i&1){
            S+=primes[i];
            mpz_mul_2exp(tmp,prod,primes[i]);
            mpz_sub(prod,tmp,prod);
        }
        // Target prod / den. Track left and right denominators and
        // cross differences x=prod*l-den*left, y=den*right-prod*r.
        mpz_set_ui(den,0);mpz_setbit(den,S);
        mpz_set_ui(l,1);mpz_set_ui(r,1);
        mpz_set(x,prod);mpz_sub(y,den,prod);
        for(;;){
            mpz_add(tmp,l,r);
            if(mpz_cmp(tmp,cap)>0) break;
            steps++;
            size_t h=mpz_sizeinbase(x,2), j=mpz_sizeinbase(y,2);
            if(j>h)h=j;
            if(h>64){
                uint64_t u=lead(x,h-62),v=lead(y,h-62);
                uint64_t a=1,b=0,c=0,d=1;
                while(u>(1ULL<<32) && v>(1ULL<<32) && u!=v){
                    if(u>v){uint64_t q=(u-1)/v;
                        if(q>((1ULL<<28)-b)/d)break;
                        u-=q*v; a+=q*c; b+=q*d;
                    }else{uint64_t q=v/u;
                        if(q>((1ULL<<28)-c)/a)break;
                        v-=q*u; c+=q*a; d+=q*b;
                    }
                    if(a>=(1ULL<<28)||d>=(1ULL<<28))break;
                }
                if(b+c>0){
                    mpz_mul_ui(L,l,a);mpz_addmul_ui(L,r,b);
                    mpz_mul_ui(R,r,d);mpz_addmul_ui(R,l,c);
                    if(mpz_cmp(L,cap)<=0 && mpz_cmp(R,cap)<=0){
                        mpz_mul_ui(X,x,a);mpz_submul_ui(X,y,b);
                        mpz_mul_ui(Y,y,d);mpz_submul_ui(Y,x,c);
                        if(mpz_sgn(X)>0 && mpz_sgn(Y)>=0){
                            mpz_swap(X,x);mpz_swap(Y,y);mpz_swap(L,l);mpz_swap(R,r);
                            continue;
                        }
                    }
                }
            }
            int left=mpz_cmp(x,y)>0;
            mpz_ptr a=left?x:y,b=left?y:x,c=left?l:r,d=left?r:l;
            if(mpz_sgn(b)){
                mpz_fdiv_qr(m,z,a,b);
                if(left && !mpz_sgn(z))mpz_sub_ui(m,m,1);
                mpz_mul(tmp,m,d);mpz_add(tmp,tmp,c);
            }
            if(!mpz_sgn(b) || mpz_cmp(tmp,cap)>0){
                mpz_sub(tmp,cap,c);mpz_fdiv_q(m,tmp,d);
            }
            assert(mpz_sgn(m)>0);
            mpz_addmul(c,m,d);mpz_submul(a,m,b);
        }
        mpz_mul(tmp,x,r);mpz_addmul(tmp,y,l);
        assert(mpz_cmp(tmp,den)==0 && mpz_sgn(x)>0 && mpz_sgn(y)>=0);
        assert(mpz_cmp(l,cap)<=0 && mpz_cmp(r,cap)<=0);
        mpz_mul(tmp,prod,l);mpz_sub(tmp,tmp,x);assert(mpz_divisible_2exp_p(tmp,S));
        mpz_mul(tmp,prod,r);mpz_add(tmp,tmp,y);assert(mpz_divisible_2exp_p(tmp,S));
        mpz_add(tmp,l,r); assert(mpz_cmp(tmp,cap)>0);
        mpz_mul_2exp(err,x,PREC);
        mpz_mul_2exp(tmp,l,S);
        if(mpz_cmp(err,tmp)<=0){
            if(failed<10)printf("failure mask %lu S %d\n",mask,S);
            failed++;
        }
        if((mask-id)%(32768*stride)==0){printf("checked %lu failed %lu\n",mask+1,failed);fflush(stdout);}
    }
    printf("subsets %lu steps %lu failed %lu\n",(count+stride-1-id)/stride,steps,failed);
    mpz_clears(cap,l,r,x,y,tmp,z,m,prod,den,err,NULL);
    return failed?1:0;
}
