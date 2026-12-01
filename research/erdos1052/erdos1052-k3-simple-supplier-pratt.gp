W(r,n) = {
  my(factors=factor(n), total=0, p, e);
  for(i=1,matsize(factors)[1],
    p=factors[i,1]; e=factors[i,2];
    if(!isprime(p),error("nonprime factor"));
    if(p==2, total+=e*(r==2), total+=e*((r==p)+W(r,p+1)))
  );
  total
};

candidates(p, power, absent, bound) = {
  my(D=p^power, shift=W(2,D)-logint(D,2), seed, kept=List());
  if(W(p,D)!=power,error("unexpected transfer weight"));
  for(i=1,#absent,if(W(absent[i],D)!=0,error("unexpected omitted-prime weight")));
  for(a=1,bound,
    seed=2^a+1;
    if(W(2,seed)==a+shift && W(p,seed)==power && !sum(i=1,#absent,W(absent[i],seed)),
      listput(kept,a)
    )
  );
  Vec(kept)
};

if(candidates(5,2,[7,13],60)!=[],error("unexpected D=25 candidate"));
if(candidates(11,2,[31,61],40)!=[12],error("unexpected D=121 candidates"));
if(!isprime(17) || (2^12+1)%17!=0 || 17+1!=2*3^2,error("a=12 collision failed"));
if(candidates(7,3,[],60)!=[],error("unexpected D=343 candidate"));
print("D=25, D=121 and D=343 finite replay verified");
