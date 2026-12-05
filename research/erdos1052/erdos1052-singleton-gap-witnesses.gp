\\ Each row contains base, exponent, baseline divisor, cap,
\\ optional intermediate prime (1 for none), forbidden prime.
{ cases = [
  [3, 13, 4, 3, 1, 17],
  [3, 23, 4, 3, 1, 79],
  [3, 43, 4, 3, 1, 5179],
  [3, 43, 4, 5, 1, 5179],
  [3, 281, 4, 3, 1, 233],
  [3, 281, 4, 5, 1, 233],
  [3, 281, 4, 7, 1, 233],
  [3, 281, 4, 11, 1, 233],
  [3, 359, 4, 3, 125003, 11],
  [3, 359, 4, 5, 1, 125003],
  [3, 359, 4, 7, 1, 125003],
  [3, 359, 4, 11, 1, 125003],
  [3, 118, 10, 5, 1, 208833827],
  [3, 118, 10, 7, 1, 208833827],
  [3, 446, 10, 5, 1, 4139],
  [3, 446, 10, 7, 1, 4139],
  [3, 446, 10, 11, 1, 4139],
  [3, 446, 10, 13, 1, 4139],
  [3, 1094, 10, 5, 1, 47],
  [3, 1094, 10, 7, 1, 47],
  [3, 1094, 10, 11, 1, 47],
  [3, 1094, 10, 13, 1, 47],
  [3, 1546, 10, 5, 1, 3733],
  [3, 1546, 10, 7, 1, 3733],
  [3, 1546, 10, 11, 1, 3733],
  [3, 1546, 10, 13, 1, 3733],
  [3, 16, 2, 3, 1, 7],
  [3, 32, 2, 3, 1, 6883],
  [3, 64, 2, 3, 1, 7],
  [3, 64, 2, 5, 1, 7],
  [5, 67, 6, 5, 1, 7717],
  [5, 67, 6, 7, 1, 7717],
  [5, 101, 6, 5, 1, 47],
  [5, 101, 6, 7, 1, 47],
  [5, 103, 6, 5, 1, 11],
  [5, 103, 6, 7, 1, 11],
  [5, 229, 6, 5, 1, 29],
  [5, 229, 6, 7, 1, 29],
  [5, 229, 6, 11, 1, 29],
  [5, 347, 6, 5, 1, 2842463051],
  [5, 347, 6, 7, 1, 2842463051],
  [5, 347, 6, 11, 1, 2842463051],
  [5, 347, 6, 13, 1, 2842463051],
  [7, 61, 8, 7, 1, 277],
  [7, 74, 50, 7, 1, 1877],
  [7, 166, 50, 7, 1, 11],
  [7, 166, 50, 11, 1, 691871],
  [11, 229, 12, 11, 1, 262513],
  [11, 229, 12, 13, 1, 262513],
  [11, 439, 12, 11, 1, 1364017],
  [11, 439, 12, 13, 1, 1364017]
]; }

validate(rows) = {
  for(i = 1, #rows,
    my(row = rows[i], q = row[1], e = row[2], A = row[3], P = row[4]);
    my(intermediate = row[5], forbidden = row[6], root = (q^e + 1)/A);
    if(denominator(root) != 1 || root < 3*P^(P^2),
      error("invalid root scale at case ", i)
    );
    if(!isprime(forbidden) || forbidden <= P || forbidden >= 2*P^(P^2),
      error("invalid forbidden prime at case ", i)
    );
    if(intermediate == 1,
      if((root + 1) % forbidden, error("invalid first edge at case ", i)),
      if(!isprime(intermediate) || intermediate <= P ||
          (root + 1) % intermediate || (intermediate + 1) % forbidden,
        error("invalid two-edge witness at case ", i)
      )
    );
  );
  return(#rows);
};

certified = validate(cases);
if(certified != 51, error("unexpected case count"));
print(certified, " certified forbidden-successor witnesses");

{ for(i = 1, 3,
  my(q = [3, 7, 3][i], e = [281, 61, 359][i], r = (q^e + 1)/(q + 1));
  if(!isprime(r), error("headline quotient is not prime"));
  print(q, "^", e, " has a certified prime quotient");
); }

quit
