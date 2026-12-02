# A Fermat factor screen for the sole $3^{11}$ core

In the [remaining power-of-two phase for sole repeated $3^{11}$](erdos1052-three-v11-final-phase-anchors.md), write $a=v_2(n)=2^t$ with $t\ge20$. The verified Fermat factors below exclude the following 43 stages.

$$
\begin{gathered}
21,22,23,25,26,27,28,29,30,31,32,36,37,38,39,40,42,43,48,52,55,58,\
61,62,63,64,65,66,71,72,73,75,77,81,83,86,88,90,91,93,94,96,99.
\end{gathered}
$$

These are all stages from $20$ through $100$ for which the checked [Fermat Search catalogue](https://www.fermatsearch.org/factors/faclist.php) lists a prime factor. In particular this test leaves stage $20$ open. Where earlier [general transfer-support exclusions](erdos1052-fermat-transfer-support.md) apply, the present replay recovers the exclusion in the sole-$3^{11}$ case using its specific fixed core.

For example $64658705994591851009055774868504577$ divides $2^{2^{22}}+1$ and has the verified successor path

$$
64658705994591851009055774868504577
\to979856655854674839483443\to24545490887\to142979\to2383\to149.
$$

The successor of $149$ is divisible by $5^2$. Both seed prime and later primes are distinct from $3$, so their successors would supply at least two copies to a simple $5$.

## Replay

Each listed seed factor is checked for primality and for the exact modular seed divisibility. The search starts with only known seed factors and the core successor $3^{11}+1$. It checks the complete successor factorisations it uses by reconstruction and certified primality. A duplicate simple prime or more than eleven supplied copies of $3$ contradicts the exact valuation ledger, regardless of the cofactor of the known seed factors.

~~~sh
curl -fsSL 'https://www.fermatsearch.org/factors/faclist.php' -o /tmp/erdos1052-fermat-factors.html
python3 - /tmp/erdos1052-fermat-factors.html <<'PY'
from pathlib import Path
import re
import subprocess
import sys

stages = [21, 22, 23, 25, 26, 27, 28, 29, 30, 31, 32, 36, 37, 38, 39, 40,
          42, 43, 48, 52, 55, 58, 61, 62, 63, 64, 65, 66, 71, 72, 73, 75,
          77, 81, 83, 86, 88, 90, 91, 93, 94, 96, 99]
text = Path(sys.argv[1]).read_text(encoding='latin1')
factors = {stage: set() for stage in stages}
for row in re.findall(r'<tr>(.*?)</tr>', text, re.S | re.I):
    fields = [re.sub(r'<[^>]+>', '', value).strip()
              for value in re.findall(r'<td[^>]*>(.*?)</td>', row, re.S | re.I)]
    if len(fields) < 5 or not all(value.isdigit() for value in fields[:3]):
        continue
    stage, coefficient, shift = map(int, fields[:3])
    if stage in factors:
        factors[stage].add(coefficient * 2**shift + 1)
assert all(factors.values())
rows = [[stage, sorted(factors[stage])] for stage in stages]
program = f'rows={rows};\n' + r'''
contradiction(stage,seeds) = {
    my(todo=List([3^11+1]), seen=Set(seeds), copies=0, f,q,value);
    for(i=1,#seeds,
        q=seeds[i];
        if(!isprime(q) || Mod(2,q)^(2^stage)!=-1,error("seed factor"));
        listput(todo,q+1);
    );
    while(#todo,
        value=todo[#todo];listpop(todo);
        f=factorint(value);
        if(factorback(f)!=value,error("factorisation reconstruction"));
        for(i=1,matsize(f)[1],
            q=f[i,1]; if(!isprime(q),error("primality"));
            if(q==2,next);
            if(q==3,copies+=f[i,2];if(copies>11,return(1));next);
            if(f[i,2]>1 || setsearch(seen,q),return(1));
            seen=setunion(seen,[q]);listput(todo,q+1);
        );
    );
    return(0);
};
{
    my(path=[64658705994591851009055774868504577,979856655854674839483443,
             24545490887,142979,2383,149]);
    if(Mod(2,path[1])^(2^22)!=-1 || (path[#path]+1)%25,error("path endpoints"));
    for(i=1,#path,if(!isprime(path[i]),error("path primality")));
    for(i=1,#path-1,if((path[i]+1)%path[i+1],error("path edge")));
    for(i=1,#rows,
        if(!contradiction(rows[i][1],rows[i][2]),error("stage survived",rows[i][1])));
    print(#rows," Fermat stages certified");
}
'''
result = subprocess.run(['gp', '-q', '-s', '96000000'], input=program,
                        text=True, capture_output=True, check=True)
assert not result.stderr, result.stderr
assert result.stdout.strip() == '43 Fermat stages certified'
print(result.stdout, end='')
PY
~~~
