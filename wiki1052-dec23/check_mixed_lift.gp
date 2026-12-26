{
rows=0; zeros=0;ramified=0; revived=0;
forprime(r=3,47,for(j=1,4,
 n=r^j;
 forstep(m=1,101,2,
  if(m%r==0,next);
  d=n*m;
  forstep(x=3,85,2,
   if(eulerphi(d)*log(x)/log(2)>160,break);
   if(r==3 && (x^m+1)%3==0,next);
   A=polcyclo(2*d,x); Q=factor(A); total=0;
   for(i=1,matsize(Q)[1],
     q=Q[i,1]; if(q==r,ramified++;next);
     if(!isprime(q) || (q-1)%n,error("bad prime"));
     target=Mod(2,q)^((q-1)/n);
     k=0; while(k<n && Mod(-x^m,q)^k!=target,k++);
     if(k==n,error("no exponent"));
     total+=k*Q[i,2]
   );
   w=Mod(x,n)^(n/r);
   h=(lift(Mod(2,n^2)^eulerphi(n))-1)/n;
   val=sumdiv(m,s,if((x^s+1)%r,moebius(m/s)*s*(1/Mod(2,n)-1/(w^s+1)),0));
   if(Mod(m*total,n)!=h*val,error("wrong symbol ",r," ",j," ",m," ",x));
   if((m*total)%n==0,zeros++,if((m*total)%r==0,revived++;print("revived r=",r," j=",j," m=",m," x=",x," E=",total%n)));
   if(m>1,rows++)
  )
 )
));
print(rows," mixed products; including pure cases: ",zeros," zero, ",ramified," removed factors, ",revived," nonzero only at higher precision");
for(i=1,2,r=if(i==1,1093,3511);for(j=1,3,n=r^j;h=(lift(Mod(2,n^2)^eulerphi(n))-1)/n;print(r," level ",j," quotient mod n ",h);if(valuation(h+n,r)!=min(1,j),error("depth"))))
}
quit
