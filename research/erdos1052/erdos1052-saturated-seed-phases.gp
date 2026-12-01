\\ Run with gp -fq erdos1052-saturated-seed-phases.gp.
iferr({
  anchors = [5,13,113,593,2113,10177,45697,525313,1772033];
  q = 4728323318025527185996482328469;
  seed_exp = 1197211459095491634774161163260838643674282;
  all_primes = concat(anchors, [q]);
  for(i = 1, #all_primes,
    p = all_primes[i];
    if(!isprime(p), error("Expected a prime", p));
    if(Mod(2,p)^seed_exp != -1 || Mod(2,p^2)^seed_exp == -1,
      error("Incorrect seed valuation", p));
  );
  if(lcm(vector(#all_primes, i, znorder(Mod(2,all_primes[i])))) != 2*seed_exp,
    error("Incorrect exponent"));
  for(i = 1, #anchors,
    if(znorder(Mod(q,anchors[i])) != 2^i, error("Incorrect order", anchors[i]));
    for(j = 1, #anchors,
      if(i != j && (anchors[i]+1) % anchors[j] == 0,
        error("An anchor would supply another anchor"));
    );
  );
  if(q % 8 != 5, error("Incorrect return phase"));

  if(2^18 + 1 != 5*13*37*109 || 109^4 + 1 != 2*41*1721441,
    error("Incorrect a=18 factorization"));
  if(!isprime(41) || !isprime(1721441), error("Incorrect a=18 primality"));
  if(znorder(Mod(109,5)) != 2 || znorder(Mod(109,13)) != 4,
    error("Incorrect a=18 order"));

  if(2^14 + 1 != 5*29*113 || 2^58 + 1 != 5*107367629*536903681,
    error("Incorrect divisibility escalation"));
  for(i = 1, 4,
    p = [29,113,107367629,536903681][i];
    if(!isprime(p), error("Expected a prime in the escalation", p));
  );
  if(29 % 5 != 4 || 107367629 % 5 != 4 || 7*29*107367629 != 21795628687,
    error("Incorrect escalation arithmetic"));
  if(!isprime(409) || 409 % 120 != 49, error("Incorrect odd supplier minimum"));
  for(i = 0, 2, if(isprime(49+120*i), error("Found a smaller odd supplier")));
  if(valuation(znorder(Mod(2,409)),2) > 2 || isprime(529) || isprime(649),
    error("Incorrect odd supplier phase floor"));
  if(!isprime(769) || Mod(2,769)^192 != -1 || Mod(2,769^2)^192 == -1 ||
    769 + 1 != 2*5*7*11, error("Incorrect odd supplier example"));
  print("Verified seed valuations, phase orders, factorizations and residue bounds.");
}, E, print(E); quit(1));
