default(parisizemax,500000000);
{
for(j=1,5,
  n=3^j; tested=0;
  forstep(x=5,499,6,
    z=x^(n/3); A=(z^2-z+1)/3;
    if(logint(A,2)>190,break);
    Q=factor(A); total=0;
    for(i=1,matsize(Q)[1],
      q=Q[i,1]; if(!isprime(q) || (q-1)%n,error("bad prime"));
      target=Mod(2,q)^((q-1)/n);
      k=0; while(k<n && Mod(-x,q)^k!=target,k++);
      if(k==n,error("no exponent"));
      total+=k*Q[i,2]
    );
    if((total-n/3*((x+1)/3))%n,error("wrong symbol"));
    tested++
  );
  print("level ",j," checked ",tested)
)
}
quit
