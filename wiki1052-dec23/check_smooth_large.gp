for(i=7,8,b=2^i; p=if(i==7,59649589127497217,1238926361552897); q=(2^b+1)\p; if(p*q!=2^b+1 || min(p,q)<=12000000000000 || !isprime(p) || !isprime(q),error("factorisation"));print(b," ",p," ",q))
