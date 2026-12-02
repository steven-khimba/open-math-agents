
/* Known prime factors from the Mlucas table, one for each available stage. */
rows=[[21,4485296422913],[22,64658705994591851009055774868504577],[23,167772161],[25,25991531462657],[26,76861124116481],[27,151413703311361],[28,1766730974551267606529],[29,2405286912458753],[30,640126220763137],[31,46931635677864055013377],[32,25409026523137],[36,2748779069441],[37,701179711390136401921],[38,6597069766657],[39,46179488366593],[40,326895348124320718380574179329],[42,1529992420282859521],[43,7482850493766970889994241],[48,2408911986953445595315961857],[52,74201307460556292097],[55,4179340454199820289],[58,219055085875300925441],[61,4057181540151185357230047233],[62,12857380619375557476353],[63,1328165573307087716353],[64,2634732075339197803231444993]];

/* Given A^x=Y with x=-1 modulo a power of two at least the
   2-part of ord(A), decide whether some odd component of x works. */
possible(A,Y,s)={
  my(o,u,odd);
  if(Y==0,return(0));
  o=znorder(A); u=valuation(o,2); odd=o/2^u;
  if(s<u,error("Exponent congruence does not fix the full 2-part"));
  return((Y*A)^odd==1);
};

k=20;
for(row=1,#rows,j=rows[row][1];L=rows[row][2];if(j<k,error("Non-increasing stage"));cert=primecert(L);if(cert==0||!primecertisvalid(cert),error("Bad primality certificate"));if(Mod(2,L)^(2^j)!=-1,error("Not a factor of the claimed Fermat number"));if(znorder(Mod(2,L))!=2^(j+1),error("Wrong order of two"));s=valuation(L-1,2);if(s>7340033,error("Established exponent congruence is too short"));lifts=2^(j+1-k);P=vector(lifts,t,Mod(2,L)^(1+(t-1)*2^k)-1);for(t=1,lifts,if(P[t]+1==0,error("Zero denominator")));supplier_count=0;supplier_code=-1;for(a=1,lifts,for(b=1,lifts,A=P[a];Y=P[b]*(A+1)-1;if(possible(A,Y,s),supplier_count++;supplier_code=(a-1)*lifts+(b-1))));if(supplier_count!=1||supplier_code!=0,error("Supplier lift is not unique"));reverse_count=0;reverse_code=-1;for(a=1,lifts,A=P[a];Y=A;if(possible(A,Y,s),reverse_count++;reverse_code=a-1));if(reverse_count!=1||reverse_code!=0,error("Reverse lift is not unique"));k=j+1;print("F",j," factor ",L," certified; unique lift to 2^",k," (",lifts," residue choices, v2(L-1)=",s,")"));
print("Certified jump chain: d,c,z = 1 (mod 2^",k,").");
indexdivisors=[3,5,29,3,7];
for(j=1,#indexdivisors,n=1+j*2^65;q=indexdivisors[j];if(q<=1||q>=n||n%q!=0,error("Index proper-divisor witness failed")));
zmin=1+6*2^65;dmin=2^65*zmin+1;
if(zmin!=221360928884514619393||dmin!=8166776806102523123157884066509856178177,error("Threshold arithmetic failed"));
print("First five positive index lifts are composite; z >= ",zmin," and d >= ",dmin,".");
