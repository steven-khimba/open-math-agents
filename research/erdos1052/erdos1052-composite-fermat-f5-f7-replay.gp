\\ Certify the dominant prime of F_5, F_6 and F_7 cannot repeat as the
\\ largest odd row at overlap one.
\\ Published seed factors: https://www.fermatsearch.org/factors/composite.php
\\ The program verifies each seed factorization and primality directly.
\\ Run: gp -fq research/erdos1052/erdos1052-composite-fermat-f5-f7-replay.gp

check(condition, message) =
{
  if(!condition, error(message));
}

lift_root(root, dyadic_exponent, powers, max_depth) =
{
  my(depth = 1, residue = root, value);
  while(depth < max_depth,
    depth = min(2 * depth, max_depth);
    value = Mod(residue, powers[depth]);
    residue = lift(value - (value^dyadic_exponent + 1) /
                          (dyadic_exponent * value^(dyadic_exponent - 1)));
  );
  value = Mod(residue, powers[max_depth]);
  check(value^dyadic_exponent == -1, "invalid lift");
  return(value);
}

check_repeated_donor(a, prime, cofactor, cut_bound, expected_depth, small_divisor) =
{
  my(max_depth = 0, power = 1);
  while(power * prime < cut_bound^a,
    max_depth++;
    power *= prime;
  );
  check(max_depth == expected_depth, "unexpected size-cut bound");

  my(powers = vector(max_depth + 1, index, prime^index));
  my(base_floor = prime / (4 * cofactor), exponent_cutoff = 2);
  while(base_floor^exponent_cutoff < powers[max_depth + 1], exponent_cutoff++);
  check(exponent_cutoff < prime, "odd part of exponent may be divisible by p");

  \\ A reduced dyadic part 1 gives Q == -1 modulo p^n and cannot occur.
  \\ Otherwise Q^F < p^(n+1), F >= 2 implies Q < p^n.
  my(hits = List(), dyadic_exponent = 2);
  while(dyadic_exponent <= a,
    my(start_depth = 1, floor_power = base_floor^dyadic_exponent);
    while(start_depth <= max_depth && floor_power >= powers[start_depth + 1],
      start_depth++;
    );
    if(start_depth <= max_depth,
      my(root = lift_root(2^(a / dyadic_exponent) % prime,
                          dyadic_exponent, powers, max_depth));
      my(root_square = root^2);
      forstep(j = 1, dyadic_exponent - 1, 2,
        my(full_residue = lift(root));
        for(depth = start_depth, max_depth,
          my(modulus = powers[depth], positive = full_residue % modulus);
          my(odd_residue = if(positive % 2, positive, modulus - positive));
          if(dyadic_exponent * logint(odd_residue, 2) <= logint(powers[depth + 1], 2),
            if(odd_residue^dyadic_exponent < powers[depth + 1],
              listput(hits, [depth, dyadic_exponent, odd_residue]);
            );
          );
        );
        root *= root_square;
      );
    );
    dyadic_exponent *= 2;
  );

  my(square_candidate = prime - 2^(a / 2));
  check(Vec(hits) == [[1, 2, square_candidate]], "unexpected surviving residues");
  check(square_candidate > small_divisor && square_candidate % small_divisor == 0,
        "square candidate lacks its advertised proper divisor");
  print("  n <= ", max_depth, ", reduced F < ", exponent_cutoff,
        ", unique square-base candidate ", square_candidate, " divisible by ", small_divisor);
}

check_simple_donor(prime, cofactor, cut_bound, chain) =
{
  my(minimum_donor = 2 * prime - 1, max_j = cut_bound \ (2 * prime));
  check(max_j < minimum_donor, "a large chain prime could divide j");
  my(totals = Map(), sources = concat([prime^2], chain));
  mapput(totals, cofactor, 1);
  for(row_index = 1, #sources,
    my(row = sources[row_index], output = factor(row + 1), found_next = 0);
    check(factorback(output) == row + 1, "incomplete successor factorization");
    for(i = 1, matsize(output)[1],
      my(base = output[i, 1], multiplicity = output[i, 2], previous = 0);
      check(isprime(base), "uncertified successor prime");
      if(base == 2, next);
      mapisdefined(totals, base, &previous);
      mapput(totals, base, previous + multiplicity);
      if(row_index <= #chain && base == chain[row_index] && multiplicity == 1,
        found_next = 1;
      );
    );
    check(row_index > #chain || found_next, "fixed chain edge missing");
  );

  for(i = 1, #chain,
    check(minimum_donor < chain[i] && chain[i] < sources[i], "wrong chain order");
    check(chain[i] % prime != prime - 1, "chain prime could be the terminal donor");
    check(mapget(totals, chain[i]) == 1, "large chain prime has multiple fixed payments");
    mapdelete(totals, chain[i]);
  );
  my(remaining = Mat(totals));
  for(i = 1, matsize(remaining)[1],
    my(base = remaining[i, 1], exponent = remaining[i, 2]);
    check(base^exponent < minimum_donor, "off-chain primary too large");
  );
  print("  simple donor j <= ", max_j, ", forced upper chain ", chain);
}

check_seed(a, cofactor, expected_depth, small_divisor, chain) =
{
  my(seed = 2^a + 1);
  check(seed % cofactor == 0, "claimed cofactor does not divide the seed");
  my(prime = seed / cofactor, cut_bound = (a + 1) * (seed + 1));
  check(isprime(cofactor) && isprime(prime), "seed factors not prime");
  check(Mod(2, prime)^a == -1, "wrong order for 2");
  check(prime >= 4 * cofactor, "base lower bound unavailable");
  print("a = ", a, ", verified factors ", cofactor, " and ", prime);
  check_repeated_donor(a, prime, cofactor, cut_bound, expected_depth, small_divisor);
  check_simple_donor(prime, cofactor, cut_bound, chain);
}

main() =
{
  check_seed(32, 641, 52, 3,
             [4489558797389, 149651959913]);
  check_seed(64, 274177, 97, 5,
             [1499884722325604980921, 749942361162802490461, 3087885340734407]);
  check_seed(128, 59649589127497217, 239, 5,
             [15032988832150943034102367589]);
}

main();
