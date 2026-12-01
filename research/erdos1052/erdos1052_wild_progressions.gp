W(r,n) = {
  my(F = factor(n), s = 0);
  for(i = 1, matsize(F)[1],
    if(!isprime(F[i,1]), error("factor is not prime"));
    s += F[i,2] * wp(r, F[i,1])
  );
  s
};

wp(r,p) = {
  if(p == 2, return(r == 2));
  (p == r) + W(r, p + 1)
};

ck(x) = if(!x, error("assertion failed"));

check_divisor(d, q) = {
  ck(isprime(q));
  ck((2^d + 1) % q == 0);
};

check_divisor(152, 257);
check_divisor(152, 27361);
ck(W(11, 257 * 27361) == 2);

check_divisor(206, 5);
check_divisor(206, 41201);
ck(W(3, 5 * 41201) == 6);
ck(W(5, 5 * 41201) >= 2);

check_divisor(218, 5);
check_divisor(218, 5669);
ck(W(3, 5 * 5669) == 6);
ck(W(5, 5 * 5669) >= 2);

check_divisor(226, 5);
check_divisor(226, 58309);
ck(W(5, 5 * 58309) >= 2);

check_divisor(209, 3);
check_divisor(209, 419);
check_divisor(209, 683);
check_divisor(209, 174763);
ck(W(3, 3 * 419 * 683 * 174763) == 9);

check_divisor(233, 3);
check_divisor(233, 467);
check_divisor(233, 27961);
ck(W(31, 3 * 467 * 27961) >= 1);

\\ Full-seed checks for further v2(a)=1 prime classes beyond the separate
\\ odd-prime cutoff 97.  Exact values are recorded to make the replay stable.
ck(W(3, 2^214 + 1) == 50);
ck(W(3, 2^254 + 1) == 60);
ck(W(3, 2^262 + 1) == 69);
ck(W(3, 2^274 + 1) == 65);
ck(W(3, 2^278 + 1) == 61);
ck(W(3, 2^298 + 1) == 75);
ck(W(3, 2^314 + 1) == 77);
ck(W(3, 2^362 + 1) == 82);

print("wild D=243 progressions verified");
