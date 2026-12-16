\\ Run with: printf 'limit=1000; read("erdos938/dec16-small-square-coefficients.gp");\n' | gp -fq -s 256M
field = bnfinit(z^2 - 2, 1);
if (!bnfcertify(field), error("could not certify Q(sqrt(2))"));
root2 = Mod(z, z^2 - 2);
fundamental = 1 + root2;

solve_coefficient(a) = {
  my(generators = bnfisintnorm(field, a));
  my(unit, weight, P, Q, form, solutions, delta, value, x_value, b, hits = List());
  for (j = 1, #generators,
    for (unit_power = 0, 2,
      unit = fundamental^unit_power;
      weight = lift(unit * generators[j]^2);
      P = polcoef(weight, 0);
      Q = polcoef(weight, 1);
      \\ If Q=0, the form is P*v*(3*u^2+2*v^2) and cannot be 1.
      if (Q == 0, next);
      form = Q*t^3 + 3*P*t^2 + 6*Q*t + 2*P;
      \\ GP documents an unconditional result for right-hand side 1 at either flag.
      solutions = thue(thueinit(form, certify_thue), 1);
      for (k = 1, #solutions,
        delta = solutions[k][1] + solutions[k][2]*root2;
        value = lift(weight * delta^3);
        if (polcoef(value, 1) != 1, error("invalid binary form solution"));
        x_value = abs(polcoef(value, 0));
        b = (-1)^unit_power * norm(delta);
        if (x_value >= 3 && b >= 2 && issquarefree(b),
          if (x_value^2 - a^2*b^3 != 2, error("invalid norm identity"));
          listput(hits, [x_value, b, a]);
        );
      );
    );
  );
  Set(Vec(hits));
};

run_scan(first, limit) = {
  my(hits);
  forstep (a = first, limit, 2,
    if (trace_scan, print("Solving square coefficient ", a));
    hits = solve_coefficient(a);
    for (k = 1, #hits, print(hits[k]));
    if (a % 1000 == 999, print("Checked odd square coefficients up to ", a));
  );
  print("Completed square coefficients up to ", limit);
};

if (type(limit) != "t_INT" || limit < 1, error("set limit before reading this file"));
if (type(certify_thue) != "t_INT", certify_thue = 0);
if (type(first) != "t_INT", first = 1);
if (type(trace_scan) != "t_INT", trace_scan = 0);
if (first < 1 || first > limit || first % 2 == 0, error("require positive odd first <= limit"));
run_scan(first, limit);
