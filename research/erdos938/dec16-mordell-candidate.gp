\\ Run with: gp -fq -s 256M erdos938/dec16-mordell-candidate.gp
main() = {
  my(p = 39028039587479, epsilon, u, v, t, s, endpoint, lower, upper, a, q);
  if (!isprime(p) || p % 8 != 7, error("invalid prime core"));
  epsilon = quadunit(4*p);
  u = component(epsilon, 2);
  v = component(epsilon, 3);
  if (u^2 - p*v^2 != 1 || v % p != 0, error("fundamental unit check failed"));
  if (u % 2 != 0 || (u - 1) % p != 0, error("unit does not split as required"));
  t = sqrtint(u + 1);
  s = sqrtint((u - 1)/p);
  if (t^2 != u + 1 || p*s^2 != u - 1 || t*s != v, error("norm-two recovery failed"));
  if (s % p != 0, error("coefficient does not contain the prime core"));
  lower = (t - 2)^2;
  upper = t^2 - 2;
  endpoint = p^3 * (s/p)^2;
  if (upper != endpoint, error("powerful endpoint failed"));
  print("core=", p, " x_digits=", logint(t, 10)+1, " x_bits=", exponent(t)+1);
  print("x_mod_10^20=", t % 10^20, " a_mod_10^20=", (s/p) % 10^20);
  for (b = 2, 5000,
    if (!issquarefree(b) || b == p, next);
    a = sqrtint((upper - 1) \ b^3);
    q = a^2 * b^3;
    if (q > lower,
      if (q >= upper || q == (t - 1)^2, error("invalid intruder"));
      print("intruder_core=", b, " intruder_square_coefficient_mod_10^20=", a % 10^20);
      return;
    );
  );
  print("survives squarefree cores through 5000");
};
main();
