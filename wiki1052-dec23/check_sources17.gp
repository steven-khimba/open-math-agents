default(parisizemax, 1000000000);
checks=0; cases=0;
{
for(n=1,20,
  for(r=0,n-1,
    if(n%2==0 && r%2==0,next);
    cases++;
    f=factor(x^n+2^r)[,1];
    for(j=1,#f,
      w=nfrootsof1(nfinit(f[j]))[1];
      if((2*gcd(n,r))%w,error([n,r,f[j],w]));
      checks++;
    )
  )
);
}
print(cases," admissible (N,r) pairs, ",checks," irreducible factors passed");
if(nfrootsof1(nfinit(x^2+1))[1]!=4,error("control failed"));
print("Even-a negative control N=2, r=0 has four roots of unity");
