# A seed screen for the odd prime exponent of the sole $3^{11}$ core

If the sole repeated odd component is $3^{11}$ and $a=v_2(n)$ is odd, the [phase restriction](erdos1052-three-v11-high-phase-gap.md#odd-exponents) forces $a$ to be prime and at least $179$. The exact screen here raises the lower bound to $1259$. Only $1259,1433,1459$ survive the screen below $1500$.

A prime factor of $2^a+1$ other than $3$ must be a simple row. Every odd prime factor of its successor is also a simple row unless it equals $3$. A second occurrence of a simple prime contradicts its valuation capacity of one. The repeated core starts by supplying the factors of $3^{11}+1$, and the seed supplies one copy of $3$ because $a$ is prime above $3$. More than eleven copies of $3$ in the expanded successors also contradict the capacity. The replay starts with verified seed factors from the [29 November 2026 Cunningham main tables](https://homes.cerias.purdue.edu/~ssw/cun/pmain1126a.txt). A partial successor factorisation suffices whenever it gives a collision. Every used factor is certified prime, and the complete factorisation of a successor is unnecessary.

For $a=199$, the partial search is supplemented by the exact path

$$
267823007376498379256993682056860433753700498963798805883563
\ \longrightarrow\ 251951573867253012259144010843
\ \longrightarrow\ 6196240320749.
$$

The final successor is divisible by $5^2$. The longest paths in the screen use no bound on the number of simple rows in $n$. An exponent above the cutoff, or one of the three survivors, remains outside this exclusion.

## Replay

Download the dated table and give its local path to the Python block. Python parses the printed factors and reconstructs a last factor labelled `P`. PARI/GP checks each root by modular exponentiation and certified primality, so the proof does not assume the table is correct. The table for the checked run has SHA-256 `5a917968983744c9eaba595a553b4867952e06ee1ad78eb5dc30c8cb3d278670`.

~~~sh
curl -fsSL 'https://homes.cerias.purdue.edu/~ssw/cun/pmain1126a.txt' -o /tmp/cunningham-pmain1126a.txt
python3 - /tmp/cunningham-pmain1126a.txt <<'PY'
from math import isqrt, prod
from pathlib import Path
import re
import subprocess
import sys

primes = [p for p in range(179, 1500, 2)
          if all(p % q for q in range(3, isqrt(p) + 1, 2))]
text = Path(sys.argv[1]).read_text()
table = text.split('Table 2+(odd)', 1)[1].split('Table 2LM', 1)[0]
rows = re.split(r'(?m)^\s+(\d+)\s+(?=[(0-9])', table)
seed_factors = {}
for exponent, data in zip(rows[1::2], rows[2::2], strict=True):
    exponent = int(exponent)
    if exponent not in primes:
        continue
    data = re.sub(r'^\(\d+(?:,\d+)*\)\s*', '', data.strip())
    data = re.sub(r'\\\s+', '', data)
    tokens = ''.join(data.split()).split('.')
    factors = [int(token) for token in tokens if token.isdigit()]
    remainder, residue = divmod((2**exponent + 1) // 3, prod(factors))
    assert residue == 0
    if tokens[-1].startswith('P'):
        assert len(str(remainder)) == int(tokens[-1][1:])
        factors.append(remainder)
    assert len(set(factors)) == len(factors)
    seed_factors[exponent] = factors
assert sorted(seed_factors) == primes and len(primes) == 199

rows = [[e, seed_factors[e]] for e in primes]
program = f'rows={rows};\n' + r'''
passes(seed_index, seeds) = {
    my(todo=List([3^11+1]), seen=Set(seeds), copies=1, value, f, q);
    for(i=1,#seeds,
        q=seeds[i];
        if(!isprime(q) || Mod(2,q)^seed_index!=-1,error("seed factor"));
        listput(todo,q+1);
    );
    while(#todo,
        value=todo[#todo];listpop(todo);
        f=factor(value,1000000);
        if(factorback(f)!=value,error("successor factorisation"));
        for(i=1,matsize(f)[1],
            q=f[i,1];
            if(q==2 || !isprime(q),next);
            if(q==3,copies+=f[i,2];if(copies>11,return(0));next);
            if(f[i,2]>1 || setsearch(seen,q),return(0));
            seen=setunion(seen,[q]);listput(todo,q+1);
        );
    );
    return(1);
};
{
    my(path=[267823007376498379256993682056860433753700498963798805883563,
             251951573867253012259144010843,6196240320749],
       survivors=List());
    if(Mod(2,path[1])^199!=-1 || (path[#path]+1)%25,error("path endpoints"));
    for(i=1,#path,if(!isprime(path[i]),error("path primality")));
    for(i=1,#path-1,if((path[i]+1)%path[i+1],error("path divisibility")));
    for(i=1,#rows,
        if(rows[i][1]!=199 && passes(rows[i][1],rows[i][2]),
            listput(survivors,rows[i][1]));
    );
    if(Vec(survivors)!=[1259,1433,1459],error("unexpected survivors"));
    print("199 prime indices checked. Survivors: ",Vec(survivors));
}
'''
result = subprocess.run(['gp', '-q', '-s', '96000000'], input=program,
                        text=True, capture_output=True, check=True)
assert not result.stderr, result.stderr
assert result.stdout.strip() == '199 prime indices checked. Survivors: [1259, 1433, 1459]'
print(result.stdout, end='')
PY
~~~
