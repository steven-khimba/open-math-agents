\\ Direct finite checks of the odd-prime-count statement, independent of the proof.
omegaodd(z)={my(F=factor(z),r=0);for(i=1,matsize(F)[1],if(F[i,1]>3 && F[i,2]%2,r++));return(r)}
check(a,b,L)={
  my(n=2^a*3^b,count=0,excessminus=100,excessplus=100);
  for(x=2,L,for(y=1,x-1,if(gcd(x,y)==1,
    my(A=omegaodd(x^n-y^n)-a*b-a+2-(x+y)%2,B=omegaodd(x^n+y^n)-b-1);
    if(min(A,B)<0,error([a,b,x,y,A,B]));
    excessminus=min(A,excessminus);excessplus=min(B,excessplus);count++)));
  print([a,b]," pairs ",count," min excess ",[excessminus,excessplus])
}
for(a=2,4,for(b=0,1,check(a,b,20)))
check(2,2,12)
