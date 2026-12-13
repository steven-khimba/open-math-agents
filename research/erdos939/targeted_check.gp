check(A,B,r,d,U,V,W,k,l,j)={
  my(n=r^d,m=r^(d+1),x=Mod(A,l)^k,y=Mod(B,l)^k,X=Mod(A,m)^(r-1),Y=Mod(B,m)^(r-1),z=Mod(1,l),hits=0);
  if(!isprime(l) || l!=k*n+1 || k%r==0 || U+V+W!=0 || (U*V*W)%l==0,error("data"));
  if(znorder(x)!=n || znorder(X)!=n || x^j!=y || X^j!=Y,error("map"));
  if((Mod(U,m)/V)^(r-1)==1,error("no separation"));
  for(i=1,n,if(((-W-V*z)/U)^n==1,hits++);z*=x);
  if(hits!=1,error("intersection"));
  print([r,l,n,hits,lift((Mod(U,m)/V)^(r-1)),lift((Mod(U,l)/V)^k)]);
}
check(2,83,67,1,16,-83,67,94,6299,22)
check(2,89,73,1,16,-89,73,654,47743,66)
check(151,251,331,2,151^3,251^2,-32*331^2,868410,95143868011,93509)
