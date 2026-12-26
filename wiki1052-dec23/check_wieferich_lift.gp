{
rows=0;
forprime(r=3,47,
  for(j=1,5,
    n=r^j; tested=0;
    forstep(x=3,121,2,
      if((x+1)%r==0,next);
      if(eulerphi(n)*log(x)/log(2)>175,break);
      A=(x^n+1)/(x^(n/r)+1);
      Q=factor(A); total=0;
      for(i=1,matsize(Q)[1],
        q=Q[i,1]; if(!isprime(q) || (q-1)%n,error("bad prime"));
        target=Mod(2,q)^((q-1)/n);
        k=0; while(k<n && Mod(-x,q)^k!=target,k++);
        if(k==n,error("no exponent"));
        total+=k*Q[i,2]
      );
      w=Mod(x,n)^(n/r);
      h=(lift(Mod(2,n^2)^eulerphi(n))-1)/n;
      if(Mod(total,n)!=h*(1/Mod(2,n)-1/(w+1)),error("wrong symbol ",r," ",j," ",x," ",total));
      tested++
    );
    if(tested,print("r=",r," j=",j," cases=",tested));
    rows+=tested
  )
);
print("total ",rows)
}
quit
