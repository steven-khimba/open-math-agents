check(p, ell, depth) = {
  my(target=1, power, layer, factors, q, witness, smallest_mersenne, least_other_cost);
  if(!isprime(p) || (p+1)!=2^valuation(p+1,2), error("source must be Mersenne prime"));
  if(!isprime(ell) || ell==2, error("layer index must be odd prime"));
  for(j=1,depth,
    power=ell*target;
    layer=(p^power+1)/(p^target+1);
    if(denominator(layer)!=1, error("non-integral layer"));
    factors=factor(layer); witness=0; smallest_mersenne=0; least_other_cost=0;
    for(i=1,matsize(factors)[1],
      q=factors[i,1];
      if(!isprime(q) || znorder(Mod(p,q))!=2*power, error("bad primitive order"));
      if(q+1==2^valuation(q+1,2),
        if(!smallest_mersenne, smallest_mersenne=q);
        if(q>p,witness=1),
        witness=1;
        if(!least_other_cost || valuation(q+1,2)<least_other_cost,least_other_cost=valuation(q+1,2))
      )
    );
    if(!witness, error("missing larger or non-Mersenne recipient"));
    if(smallest_mersenne && smallest_mersenne<=p && (!least_other_cost || least_other_cost>=valuation(smallest_mersenne+1,2)),error("missing lower-cost non-Mersenne recipient"));
    print([p,power,Vec(factors[,1])]);
    target=power
  );
};
check(3,3,3); check(3,5,2); check(7,3,2); check(31,3,2); check(127,3,2); check(8191,3,2);
if(31^3+1!=32*7^2*19,error("incorrect descending example"));
print("sample Mersenne layers verified");
