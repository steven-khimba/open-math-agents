W(r,n) = {
  my(factors=factor(n), total=0, p, e);
  for(i=1,matsize(factors)[1],
    p=factors[i,1]; e=factors[i,2];
    if(!isprime(p),error("nonprime factor"));
    if(p==2, total+=e*(r==2), total+=e*((r==p)+W(r,p+1)))
  );
  total
};

candidates(p, absent1, absent2, bound) = {
  my(D=p^2, shift=W(2,D)-logint(D,2), seed, kept=List());
  if(W(p,D)!=2 || W(absent1,D)!=0 || W(absent2,D)!=0,error("unexpected transfer weights"));
  for(a=1,bound,
    seed=2^a+1;
    if(W(2,seed)==a+shift && W(p,seed)==2 && W(absent1,seed)==0 && W(absent2,seed)==0,
      listput(kept,a)
    )
  );
  Vec(kept)
};

if(candidates(5,7,13,60)!=[],error("unexpected D=25 candidate"));
if(candidates(11,31,61,40)!=[12],error("unexpected D=121 candidates"));
if(!isprime(17) || (2^12+1)%17!=0 || 17+1!=2*3^2,error("a=12 collision failed"));
print("D=25 and D=121 finite replay verified");
