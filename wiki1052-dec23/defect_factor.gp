\\ Generate all required factorisations, largest exponent 228.
seen=Map();
record(y) = {
  my(F,q,z);
  if(y==1 || mapisdefined(seen,y),return());
  F=factor(y);
  if(factorback(F)!=y,error("product"));
  mapput(seen,y,1);
  print(y," ",Vec(F[,1])," ",Vec(F[,2]));
  for(i=1,matsize(F)[1],
    q=F[i,1]; if(!isprime(q),error("unproved prime"));
    z=q^F[i,2]+1; record(z>>valuation(z,2))
  )
}
for(a=1,228,record(2^a+1))
quit
