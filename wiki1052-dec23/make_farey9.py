from pathlib import Path
src=Path('check_farey.c').read_text()
src=src.replace('int main(void){','''#include <stdint.h>
static uint64_t lead(mpz_t x,size_t shift){
    size_t i=shift/64, j=shift%64;
    uint64_t v=mpz_getlimbn(x,i)>>j;
    return j ? v | ((uint64_t)mpz_getlimbn(x,i+1)<<(64-j)) : v;
}
int main(int argc,char **argv){
    assert(GMP_NUMB_BITS==64 && argc==3);
    int id=atoi(argv[1]),stride=atoi(argv[2]);
    assert(0<=id && id<stride);
    mpz_t X,Y,L,R; mpz_inits(X,Y,L,R,NULL);''')
src=src.replace('mask=0;mask<count;mask++','mask=id;mask<count;mask+=stride')
src=src.replace('            steps++;','''            steps++;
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
            }''')
src=src.replace('        mpz_mul_2exp(err,x,PREC);','''        mpz_mul(tmp,prod,l);mpz_sub(tmp,tmp,x);assert(mpz_divisible_2exp_p(tmp,S));
        mpz_mul(tmp,prod,r);mpz_add(tmp,tmp,y);assert(mpz_divisible_2exp_p(tmp,S));
        mpz_add(tmp,l,r); assert(mpz_cmp(tmp,cap)>0);
        mpz_mul_2exp(err,x,PREC);''')
src=src.replace('if((mask+1)%32768==0)','if((mask-id)%(32768*stride)==0)').replace('count,steps,failed','(count+stride-1-id)/stride,steps,failed')
Path('check_farey9.c').write_text(src)
