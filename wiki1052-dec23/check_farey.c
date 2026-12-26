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
int main(void){
    int primes[64],n=0;
    for(int p=2;p<K;p++) if(possible(p)){assert(n<63);primes[n++]=p;printf("%d ",p);}
    printf("\nK=%d BITS=%d PREC=%d\n",K,BITS,PREC);fflush(stdout);
    mpz_t cap,l,r,x,y,tmp,z,m,prod,den,err;
    mpz_inits(cap,l,r,x,y,tmp,z,m,prod,den,err,NULL);
    mpz_setbit(cap,BITS);
    unsigned long count=1UL<<n, failed=0,steps=0;
    for(unsigned long mask=0;mask<count;mask++){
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
        mpz_mul_2exp(err,x,PREC);
        mpz_mul_2exp(tmp,l,S);
        if(mpz_cmp(err,tmp)<=0){
            if(failed<10)printf("failure mask %lu S %d\n",mask,S);
            failed++;
        }
        if((mask+1)%32768==0){printf("checked %lu failed %lu\n",mask+1,failed);fflush(stdout);}
    }
    printf("subsets %lu steps %lu failed %lu\n",count,steps,failed);
    mpz_clears(cap,l,r,x,y,tmp,z,m,prod,den,err,NULL);
    return failed?1:0;
}
