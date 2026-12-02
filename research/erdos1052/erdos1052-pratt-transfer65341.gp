\\ Exact Pratt-weight checks for the transfer-65341 four-row ledger.
W(r, n) = {
  my(F = factor(n), weight = 0, p, e);
  if(factorback(F) != n, error("incomplete factorisation", n));
  for(i = 1, matsize(F)[1],
    p = F[i,1]; e = F[i,2];
    if(!isprime(p), error("nonprime factor", p));
    if(p == 2, weight += e * (r == 2), weight += e * ((r == p) + W(r, p+1)))
  );
  weight
};

{
  D = 65341;
  if(apply(r -> W(r, D), [2, 19, 181, 8191, 16381]) != [18, 2, 1, 0, 0],
    error("unexpected transfer weights"));
  for(a = 1, 80,
    n = 2^a + 1;
    if(W(2, n) == a + 3 && W(19, n) == 2 && W(181, n) == 1 &&
       W(8191, n) == 0 && W(16381, n) == 0, error("surviving exponent", a));
  );
  print("Transfer 65341: all exponents through 80 excluded.");
}
