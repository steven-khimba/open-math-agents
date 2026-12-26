u(x)={my(A=factor(x),z=1);for(i=1,matsize(A)[1],my(q=A[i,1]);if(!isprime(q),error("prime"));if(q!=2,z*=oddpartlocal(q+1)^A[i,2]));return(z)}
oddpartlocal(x)=x/2^valuation(x,2)
{
pairs=0; shared=0; cubes=0; higher=0; skipped=0;
forstep(p=3,201,2,
 b=max(valuation(p+1,2),valuation(p-1,2)); B=2^(b-1);
 forprime(s=3,17,
   if(s%4==3 && (p%4==1)==((p+1)%s==0),
     if(eulerphi(s^3)*log(p)/log(2)<157,
       V=prod(j=1,3,u(polcyclo(2*s^j,p)));
       if(V*(2*B)^4<s^3,error("cube"));cubes++
     )
   );
   forprime(r=s+1,60,
     if((r-1)*(s-1)*log(p)/log(2)>148,break);
     G=polcyclo(2*r*s,p); Q=polcyclo(2*r,p);
     g=u(G); v=u(Q);
     if(B*g<s,error("pair ",p," ",s," ",r));
     if(s%4==3 && 4*B^2*g*v<s*r,error("joint ",p," ",s," ",r));
     pairs++; if(G%r==0,shared++);
     if((r-1)*(s-1)*r*log(p)/log(2)<148,
       G2=polcyclo(2*r^2*s,p); Q2=polcyclo(2*r^2,p);
       if(B*u(G2)*u(Q2)<r^2,error("higher"));higher++
     )
   )
 )
);
print(pairs," pairs, ",shared," shared primes, ",cubes," cubes, ",higher," higher layers")
}
quit
