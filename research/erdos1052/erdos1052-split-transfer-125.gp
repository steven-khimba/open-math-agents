default(factor_proven, 1);

check_seed(a)={
  my(front=List([2^a+1]), used=Set([79,157,313]), out=List());
  my(units=3, cost=0, f, p, e);
  while(#front,
    f=factor(front[#front]);
    listpop(front);
    for(j=1,matsize(f)[1],
      p=f[j,1]; e=f[j,2];
      if(p==2, cost+=e; next);
      if(p==5, units-=e; if(units<0,return(0)); next);
      if(setsearch(used,p),return(0));
      used=setunion(used,Set([p]));
      listput(out,p^e); listput(front,p^e+1);
    );
  );
  if(units!=0 || cost!=a-6, return(0));
  my(n=2^a * 79 * 157 * 313 * 625 * prod(j=1,#out,out[j]));
  if((2^a+1)*80*158*314*626*prod(j=1,#out,out[j]+1)!=2*n,
     error("unitary identity failed"));
  return(n);
};

my(tested=0);
forstep(a=2,162,4, my(n=check_seed(a)); if(n,print(a," ",n)); tested++);
print(tested," seeds");
quit
