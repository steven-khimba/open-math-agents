\\ Exact replay for the two low-entropy simple-arm packets in the
\\ Erdős 1052 Pratt-weight note.  PARI/GP 2.15+.

checkprime(q) = {
  my(c = primecert(q, 1));
  if(c == 0 || !primecertisvalid(c), error("invalid prime certificate at ", q));
};

checkpacket(t, q, m) = {
  my(h, z);
  if(m != 2^t - 1 || q != 2*m - 1, error("bad packet identity"));
  checkprime(m);
  checkprime(q);
  if(znorder(Mod(2, q)) != q - 1, error("2 is not primitive at ", q));
  h = (q - 1)/2;
  if(Mod(2, q)^h != Mod(-1, q), error("bad half-order at ", q));
  z = lift(Mod(2, q^2)^h);
  if(z == q^2 - 1, error("unexpected Wieferich lift at ", q));
  if(q + 1 != 2*m || m + 1 != 2^t, error("bad arm successors"));
  print([t, q, m, q - 1, h, z]);
};

W(r,n) = {
  my(F = factor(n), total = 0);
  for(i = 1, matsize(F)[1],
    if(!isprime(F[i,1]), error("factor is not prime"));
    if(F[i,1] == 2, total += F[i,2] * (r == 2),
      total += F[i,2] * ((F[i,1] == r) + W(r, F[i,1] + 1))));
  total
};
for(i=1,3,for(j=1,2,if(W([3,31,61][i],[16381*8191,1048573*524287][j])!=0,error("nonzero forbidden weight"))));

checkpacket(13, 16381, 8191);
checkpacket(19, 1048573, 524287);

common_a = 34078590;
if(common_a != 2*lcm(2^12 - 1, 2^18 - 1), error("bad common exponent"));
checkseed(q, a) = {
  my(h = (q - 1)/2, mult = a/h);
  if(mult % 2 != 1 || mult % q == 0, error("bad LTE multiplier at ", q));
  if(Mod(2, q)^a != Mod(-1, q), error("q does not divide seed at ", q));
  print([q, a, mult, lift(Mod(2, q)^a)]);
};
checkseed(16381, common_a);
checkseed(1048573, common_a);
if(8190 % 20 != 10 || 8190 % 28 != 14, error("first forbidden class failed"));
if(524286 % 28 != 14, error("second forbidden class failed"));
if(common_a % 20 != 10 || common_a % 28 != 14, error("common exponent is not in the claimed forbidden classes"));

print("all Pratt dust checks passed");
