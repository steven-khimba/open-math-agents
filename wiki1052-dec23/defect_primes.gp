\\ Generate full p-1 factorizations for a self-contained Lucas test.
seen=Map();
certify(p) = {
  my(F);
  if(p==2 || mapisdefined(seen,p),return());
  F=factor(p-1);
  mapput(seen,p,1);
  for(i=1,matsize(F)[1],certify(F[i,1]));
  print(p," ",Vec(F[,1])," ",Vec(F[,2]));
}
