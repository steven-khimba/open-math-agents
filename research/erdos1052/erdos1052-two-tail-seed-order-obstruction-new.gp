ck(flag, message) =
{
  if (!flag, error(message));
};

x0 = 7;
x1 = 2^5*x0 - 1;
x2 = 2^19*x1 - 1;

y0 = 31;
y1 = 2*y0 - 1;
y2 = 2^19*y1 - 1;

z = 2*x2*y2 - 1;

ck(x1 == 223, "wrong x1");
ck(x2 == 116916223, "wrong x2");
ck(y1 == 61, "wrong y1");
ck(y2 == 31981567, "wrong y2");
ck(z == 7478328038522881, "wrong root");

values = [x0, x1, x2, y0, y1, y2, z];
for(i = 1, #values, ck(isprime(values[i]), "composite displayed value"));

ck(x0 + 1 == 2^3, "wrong x terminal");
ck(x1 + 1 == 2^5*x0, "wrong first x edge");
ck(x2 + 1 == 2^19*x1, "wrong second x edge");
ck(y0 + 1 == 2^5, "wrong y terminal");
ck(y1 + 1 == 2*y0, "wrong first y edge");
ck(y2 + 1 == 2^19*y1, "wrong second y edge");
ck(z + 1 == 2*x2*y2, "wrong fork");

expected_order = 339924001751040;
o = znorder(Mod(2, z));
ck(o == expected_order, "wrong exact order");
ck(o == 2^21*3*5*7*29*53231, "wrong order factorisation");

a = o/2;
ck(a == 169962000875520, "wrong seed exponent");
ck(valuation(a, 2) == 20, "wrong seed phase");
ck(lift(Mod(2, z)^a) == z - 1, "root does not divide the seed");

lifted = lift(Mod(2, z^2)^a);
ck((lifted + 1) % z^2 != 0, "root occurs more than once");

print("two-tail seed-order obstruction verified");
