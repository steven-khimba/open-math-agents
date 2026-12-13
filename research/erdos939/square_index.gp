\\ Independent PARI checks for the two fixed curves and the forcing table.
checkcurve(d,G,chains,digits)={
  my(E=ellinit([0,0,0,d,0]),N=2^(#chains+1),H,R);
  if(elltors(E)[1]!=2 || !ellisoncurve(E,G),error("basis"));
  for(k=1,#chains,
    my(m=2^k);
    for(i=1,#chains[k],
      my(q=chains[k][i],P=ellmul(E,G,m));
      if(!isprime(q) || valuation(P[1],q)!=0 || valuation(P[2],q)!=1,error("witness"));
      m=m*q;
    );
    if(m<N,error("chain too short"));
  );
  H=heightX(ellmul(E,G,8)[1]);
  R=2*(N/8)^2;
  if(H^(3*R)<=2^R*81^2*10^(3*digits),error("height"));
  print("d=",d," N=",N," H8=",H," digits bound=",digits)
}
heightX(x)=max(abs(numerator(x)),denominator(x))
for(i=0,3,forstep(s=-1,1,2,d=s*2^i;E=ellinit([0,0,0,d,0]);r=ellrank(E);if(r[1]!=r[2] || r[2]!=(d==-2 || d==8),error("rank"));print(d," rank ",r[2])))
checkcurve(-2,[-1,1],[[7,3137],[257],[2113],[127],[15359],[379903],[525313],[8191]],137119)
checkcurve(8,[1,3],[[113,14449],[2593],[8582293451372929],[107137],[2624513],[270201830074369],[36566172673],[142626817]],274177)
