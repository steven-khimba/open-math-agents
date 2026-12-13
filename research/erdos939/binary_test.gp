\\ Independent check by exact multiplicative orders, no order prefilter.
run(k)={
  my(m=if(k==-1,2,2^k),t=0);
  forprime(q=3,10^6,
    my(o=znorder(Mod(2,q)));
    if(if(k==-1,m%o==0,o%2==0 && m%o==o/2),
      my(v=valuation(lift(Mod(2,q^4)^o)-1,q));
      if(v<4,if(v!=1,error("nonsimple"));m*=q^(4-v);t++)
    )
  );
  print(k," ",t," ",logint(m,10)," ",m%1000000007," ",m%1000000009)
}
for(k=-1,6,run(k))
