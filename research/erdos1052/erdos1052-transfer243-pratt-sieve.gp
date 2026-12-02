\\ One certified Fermat divisor per excluded exponent a = 2^s.
rows = {
  [
    [7, 59649589127497217], [8, 1238926361552897],
    [9, 2424833], [10, 45592577], [11, 974849], [12, 114689],
    [13, 2710954639361], [14, 116928085873074369829035993834596371340386703423373313],
    [15, 1214251009], [16, 825753601], [17, 31065037602817],
    [18, 13631489], [19, 70525124609], [21, 4485296422913],
    [22, 64658705994591851009055774868504577], [23, 167772161],
    [25, 25991531462657], [26, 76861124116481], [27, 151413703311361],
    [28, 1766730974551267606529], [29, 2405286912458753],
    [30, 640126220763137], [31, 46931635677864055013377],
    [32, 25409026523137], [36, 2748779069441], [37, 701179711390136401921],
    [38, 6597069766657], [39, 46179488366593], [40, 326895348124320718380574179329],
    [42, 1529992420282859521], [43, 7482850493766970889994241],
    [48, 2408911986953445595315961857], [52, 74201307460556292097],
    [55, 4179340454199820289], [58, 219055085875300925441],
    [61, 4057181540151185357230047233], [62, 12857380619375557476353],
    [63, 1328165573307087716353], [64, 2634732075339197803231444993]
  ]
};

\\ Seed divisors whose combined 3-weight exceeds five at each odd index.
odd_rows = {
  [
    [83, [3, 499, 1163, 2657]],
    [89, [3, 179, 62020897]],
    [97, [3, 971]],
    [101, [3, 845100400152152934331135470251]],
    [103, [3, 415141630193]],
    [107, [3, 643, 84115747449047881488635567801]],
    [109, [3, 104124649, 2077756847362348863128179]],
    [113, [3, 227, 48817]],
    [127, [3, 56713727820156410577229101238628035243]],
    [131, [3, 1049, 4744297, 182331128681207781784391813611]],
    [137, [3, 1097, 15619]],
    [139, [3, 4506937]],
    [149, [3, 1193, 650833]],
    [151, [3, 18717738334417]],
    [157, [3, 15073, 2350291]],
    [163, [3, 11281292593]],
    [167, [3, 62357403192785191176690552862561408838653121833643]],
    [173, [3, 347, 4153]],
    [179, [3, 58745093521]],
    [181, [3, 1811, 31675363, 17810163630112624579342811733978085990447907]],
    [191, [3, 1046183622564446793972631570534611069350392574077339085483]],
    [193, [3, 6563, 35679139]],
    [197, [3, 197002597249]],
    [199, [3, 267823007376498379256993682056860433753700498963798805883563]],
    [211, [3, 4643, 9878177]],
    [223, [3, 219256122131]],
    [227, [3, 297371, 3454631579714210387]],
    [229, [3, 18754643]],
    [233, [3, 467, 27961, 352369374013660139472574531568890678155040563007620742839120913]],
    [239, [3, 340337, 32605142983704221670173899]],
    [241, [3, 2411, 10411181203]],
    [251, [3, 238451]]
  ]
};

memo = Map();
odd_pratt(p) = {
  my(nodes, F, factor_prime, count, children);
  if(p == 2, return([]));
  if(mapisdefined(memo, p, &nodes), return(nodes));
  if(!isprime(p), error("a Pratt factor is not prime", p));
  F = factor(p + 1);
  if(factorback(F) != p + 1, error("incomplete successor factorisation", p));
  nodes = [p];
  for(row = 1, matsize(F)[1],
    factor_prime = F[row,1];
    count = F[row,2];
    children = odd_pratt(factor_prime);
    for(copy = 1, count, nodes = concat(nodes, children));
  );
  mapput(memo, p, nodes);
  nodes
};

verify_fermat() = {
  my(s, p, nodes, threes, duplicates, previous = 0);
  if(#rows != 39, error("unexpected Fermat stage count"));
  for(row = 1, #rows,
    [s, p] = rows[row];
    if(s <= previous, error("Fermat stages must increase", s));
    previous = s;
    if(Mod(2,p)^(2^s) != -1, error("not a Fermat divisor", s));
    nodes = vecsort(odd_pratt(p));
    threes = sum(i = 1, #nodes, nodes[i] == 3);
    duplicates = sum(i = 2, #nodes, nodes[i] > 3 && nodes[i] == nodes[i-1]);
    if(threes <= 5 && duplicates == 0, error("no transfer obstruction", s));
  );
  print("Certified 39 Fermat stages.");
};

verify_odd() = {
  my(roots, nodes, count = 0);
  forprime(ell = 83, 251,
    count++;
    if(odd_rows[count][1] != ell, error("missing odd index", ell));
    roots = odd_rows[count][2];
    if((2^ell + 1) % prod(i = 1, #roots, roots[i]) != 0,
      error("odd-index witness is not a seed divisor", ell));
    nodes = [];
    for(i = 1, #roots, nodes = concat(nodes, odd_pratt(roots[i])));
    if(sum(i = 1, #nodes, nodes[i] == 3) <= 5, error("odd index survived", ell));
  );
  if(count != 32 || #odd_rows != count, error("unexpected odd-prime count"));
  print("Certified 32 odd-prime exponents through 251.");
};

verify_five_fermat() = {
  my(coverage = vector(48), s, p, nodes, threes, fives);
  my(early = [[2,17],[3,257],[4,65537],[5,641],[6,274177]]);
  my(parent_sieve = [20,24,33,34,35,41,44,45,46,47]);
  my(candidates = concat(early, rows));
  for(row = 1, #candidates,
    [s, p] = candidates[row];
    if(s > 48, next);
    if(Mod(2,p)^(2^s) != -1, error("not a Fermat divisor", s));
    nodes = odd_pratt(p);
    threes = sum(i = 1, #nodes, nodes[i] == 3);
    fives = sum(i = 1, #nodes, nodes[i] == 5);
    \\ Truncating the recursion at 5 deletes exactly one 3 per occurrence of 5.
    if(threes-fives < 2, error("no simple-3 collision", s));
    coverage[s]++;
  );
  for(i = 1, #parent_sieve, coverage[parent_sieve[i]]++);
  for(s = 2, 48, if(coverage[s] != 1, error("uncovered or duplicate stage",s)));
  print("Certified 37 Fermat stages for transfers supported on 5. Ten stages use the parent sieve.");
};

verify_fermat();
verify_odd();
verify_five_fermat();
