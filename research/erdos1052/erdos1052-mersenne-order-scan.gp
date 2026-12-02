exact_order(p,q,F) = {
  my(o=q-1, r);
  for(i=1,matsize(F)[1],
    r=F[i,1];
    while(o%r==0 && lift(Mod(p,q)^(o/r))==1, o/=r)
  );
  if(lift(Mod(p,q)^o)!=1,error("invalid order"));
  for(i=1,matsize(F)[1],
    r=F[i,1];
    if(o%r==0 && lift(Mod(p,q)^(o/r))==1,error("order not minimal"))
  );
  o
};
scan(bound) = {
  my(indices=List(), found=List(), q,p,F,v,o,count=0);
  forprime(c=2,bound,
    q=2^c-1;
    if(isprime(q),
      F=factor(q-1);
      v=1;
      for(i=1,matsize(F)[1],
        if(!isprime(F[i,1]),error("unproven factor of q-1"));
        v*=F[i,1]^F[i,2]
      );
      if(v!=q-1,error("factorization mismatch"));
      for(i=1,#indices,
        p=2^indices[i]-1;
        o=exact_order(p,q,F);
        if(o%2==0 && o>=6 && isprime(o/2),listput(found,[indices[i],c,o/2]))
      );
      listput(indices,c);
      count+=1;
      print(["checked index",c])
    )
  );
  if(count!=13,error("unexpected Mersenne count"));
  print(Vec(indices)); print(Vec(found));
  if(bound==521 && Vec(indices)!=[2,3,5,7,13,17,19,31,61,89,107,127,521],error("unexpected prime indices"));
  if(Vec(found)!=[[2,3,3]],error("additional order candidates"));
  print("singleton Mersenne order scan verified")
};
scan(521);
