\\ Exact replay for two conserved deep arms with a common simple seed phase.

arm1 = [3, 383, 1531, 3061, 6121, 12241, 1604452351, 210298778550271, 31034621975444551519655631402303487, 62069243950889103039311262804606973];
cost1 = [7, 2, 1, 1, 1, 17, 17, 67, 1];

arm2 = [31, 61, 7995391, 255852511, 511705021, 1023410041, 32749121311, 4395512656358801407, 8791025312717602813];
cost2 = [1, 17, 5, 1, 1, 5, 27, 1];

check_arm(rows, costs) = { if (#rows != #costs + 1, error("arm length mismatch")); for (i = 1, #rows, if (!isprime(rows[i]), error(Str("composite row: ", rows[i])))); terminal_cost = valuation(rows[1] + 1, 2); if (rows[1] + 1 != 2^terminal_cost, error("terminal has odd output")); for (i = 2, #rows, if (rows[i] + 1 != 2^costs[i - 1] * rows[i - 1], error(Str("bad successor equality at row ", i)))); total_cost = terminal_cost + sum(i = 1, #costs, costs[i]); abundance = prod(i = 1, #rows, (rows[i] + 1) / rows[i]); if (abundance != 2^total_cost / rows[#rows], error("telescoping identity failed")); return([total_cost, abundance]); };

checked1 = check_arm(arm1, cost1);
checked2 = check_arm(arm2, cost2);
if (checked1[1] != 116 || checked2[1] != 63, error("unexpected total cost"));

all_rows = concat(arm1, arm2);
if (#Set(all_rows) != #all_rows, error("the two arms intersect"));

R = arm1[#arm1];
S = arm2[#arm2];
if (R % 8 != 5 || S % 8 != 5, error("wrong Euler phase"));
if (kronecker(2, R) != -1 || kronecker(2, S) != -1, error("Euler criterion failed"));

u = (R - 1) / 2;
v = (S - 1) / 2;
a = lcm(u, v);
if (a != 7578504093243195190575464619488215413826836578638962, error("common exponent drifted"));
if (a / u % 2 != 1 || a / v % 2 != 1, error("common exponent quotient is even"));

if (valuation(lift(Mod(2, R^2)^u) + 1, R) != 1, error("R has non-simple valuation at its Euler exponent"));
if (valuation(lift(Mod(2, S^2)^v) + 1, S) != 1, error("S has non-simple valuation at its Euler exponent"));
if (valuation(lift(Mod(2, R^2)^a) + 1, R) != 1, error("R is not simple in the common seed"));
if (valuation(lift(Mod(2, S^2)^a) + 1, S) != 1, error("S is not simple in the common seed"));
if (Mod(2, R * S)^a + 1 != 0, error("root product does not divide the common seed"));
if (a <= logint(R * S, 2), error("the complementary seed factor is not proper"));
for (i = 1, #arm1 - 1, if (Mod(2, arm1[i])^a == -1, error(Str("binary collision in arm 1 at row ", i))));
for (i = 1, #arm2 - 1, if (Mod(2, arm2[i])^a == -1, error(Str("binary collision in arm 2 at row ", i))));

selected_abundance = checked1[2] * checked2[2];
if (selected_abundance != 2^179 / (R * S), error("two-arm abundance identity failed"));
if (!(selected_abundance > 1 && selected_abundance < 2), error("selected abundance is outside (1,2)"));

print("PARI primality and 17 successor equalities: exact");
print("arm costs: ", checked1[1], ", ", checked2[1]);
print("root residues mod 8: ", R % 8, ", ", S % 8);
print("gcd Euler exponents: ", gcd(u, v));
print("common seed exponent decimal digits: ", #digits(a));
print("common seed root valuations: 1, 1");
print("extra binary payments to internal arm rows: none");
print("selected abundance is in (1,2): exact");

