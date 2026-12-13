\\ Auxiliary rank and torsion checks for the two-variable extension.
check(s,d)={
  my(E=ellinit([0,s*d,0,d^2,0]),R=ellrank(E),T=elltors(E));
  if(R[2]!=0,error("rank"));
  if(T[1]!=if((s==-1 && d==1) || (s==1 && d==3),4,2),error("order"));
  for(i=1,#T[3],if(!setsearch(Set([0,d]),T[3][i][1]),error("torsion abscissa")));
  print([s,d]," rank ",R[2]," torsion ",T," counts at 5,7 ",[ellcard(E,5),ellcard(E,7)])
}
forstep(s=-1,1,2,forstep(d=1,3,2,check(s,d)))
E=ellinit([0,0,0,4,0]);print("twice-square case ",ellrank(E)," ",elltors(E))
