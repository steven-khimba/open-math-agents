\\ Exact Pratt-weight checks for the D=243 infinite sieve.

W(r,n) = {
  my(F = factor(n), s = 0);
  for(i = 1, matsize(F)[1], if(!isprime(F[i,1]), error("factor is not prime")); s += F[i,2] * wp(r, F[i,1]));
  s
};

wp(r,p) = {
  if(p == 2, return(r == 2));
  (p == r) + W(r, p + 1)
};

ck(x) = if(!x, error("assertion failed"));

ck(W(2, 244) == 8);
ck(W(2, 3) == 2);
ck(W(3, 244) == 0);
ck(W(3, 3) == 1);
ck(W(31, 244) == 1);
ck(W(61, 244) == 1);

ck(factor(2^10 + 1) == [5,2; 41,1]);
ck(W(5, 2^10 + 1) == 2);

ck(factor(2^12 + 1) == [17,1; 241,1]);
ck(W(11, 2^12 + 1) == 2);

ck(factor(2^14 + 1) == [5,1; 29,1; 113,1]);
ck(W(5, 2^14 + 1) == 3);

ck(factor(2^21 + 1) == [3,2; 43,1; 5419,1]);
ck(W(3, 2^21 + 1) == 6);

ck((2^30 + 1) % 61 == 0);
ck(W(61, 2^30 + 1) >= 1);

ck(factor(2^27 + 1) == [3,4; 19,1; 87211,1]);
ck(W(3, 2^27 + 1) == 8);
ck(Mod(2,729)^81 == 242);
ck(valuation(2^243 + 1,3) == 6);
print("D=243 Pratt-weight progression checks passed.");
