\\ Standalone exact replay for the v2(a)=1 order-spectrum sieve.

W(r,n) = {
  my(F = factor(n), s = 0, p, e);
  for(i = 1, matsize(F)[1],
    p = F[i,1]; e = F[i,2];
    if(!isprime(p), error("factor() returned a non-proven prime"));
    s += e * wp(r,p)
  );
  s
};

wp(r,p) = {
  if(p == 2, return(r == 2));
  (p == r) + W(r,p+1)
};

ck(x,msg) = if(!x,error(msg));

\\ q=5,7,11 are killed by duplicate 5-weight.
smallq = [5,7,11];
smallw5 = [2,3,4];
for(i=1,#smallq,{
  q=smallq[i];
  ck(W(5,2^(2*q)+1)==smallw5[i],"wrong small-q W5")
});

\\ Every prime q from 13 through 97 is killed by 3-weight > 5.
qs = [13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97];
w3s = [10,10,10,11,13,10,22,23,22,20,25,29,28,29,33,36,47,43,39,46];
for(i=1,#qs,{
  q=qs[i];
  ck(isprime(q),"q is not prime");
  got=W(3,2^(2*q)+1);
  ck(got==w3s[i],"wrong q-list W3");
  ck(got>5,"q-list W3 does not violate the D=243 budget")
});

\\ The 3^3 divisor is also impossible when v2(a)=1.
ck(W(3,2^54+1)==8,"wrong W3 at d=54");

\\ Short transparent d=26 certificate.
ck(factor(2^26+1)==[5,1;53,1;157,1;1613,1],"wrong d=26 factorisation");
ck(wp(3,5)==1,"wrong W3(5)");
ck(wp(3,53)==3,"wrong W3(53)");
ck(wp(3,157)==1,"wrong W3(157)");
ck(wp(3,1613)==5,"wrong W3(1613)");
ck(W(3,2^26+1)==10,"wrong W3 at d=26");

\\ Seven terminal, zero-charge prime tree.
t1=7; t2=131071; t3=2147483647; t4=127;
t5=8191; t6=2305843009213693951; t7=524287;
D=7516135423;
C=32281555819059855361;
B=8597814827329732751334047743;
E=2417556491324078995538047;
A=41571406094026821606692125656929507264980977341955841;
P=43590695573638080439415588968589201150870163335364004020733;

nodes=[t1,t2,t3,t4,t5,t6,t7,D,C,B,E,A,P];
for(i=1,#nodes,ck(isprime(nodes[i]),"tree node is not proven prime"));
for(i=1,#nodes,for(j=i+1,#nodes,ck(nodes[i]!=nodes[j],"tree nodes collide")));

ck(t1+1==2^3,"wrong terminal t1");
ck(t2+1==2^17,"wrong terminal t2");
ck(t3+1==2^31,"wrong terminal t3");
ck(t4+1==2^7,"wrong terminal t4");
ck(t5+1==2^13,"wrong terminal t5");
ck(t6+1==2^61,"wrong terminal t6");
ck(t7+1==2^19,"wrong terminal t7");

ck(D+1==2^13*t1*t2,"wrong D successor");
ck(C+1==2*D*t3,"wrong C successor");
ck(B+1==2^21*C*t4,"wrong B successor");
ck(E+1==2^7*t5*t6,"wrong E successor");
ck(A+1==2*B*E,"wrong A successor");
ck(P+1==2*A*t7,"wrong P successor");

ck(W(3,P)==0,"tree has nonzero W3");
ck(W(31,P)==0,"tree has nonzero W31");
ck(W(61,P)==0,"tree has nonzero W61");
ck(W(2,P)==195,"tree has wrong W2");

\\ P is seed-compatible locally, but its exact half-order is globally killed.
ord=znorder(Mod(2,P));
ck(ord==P-1,"2 is not primitive modulo P");
a0=ord/2;
ck(valuation(a0,2)==1,"half-order does not have v2=1");
ck(Mod(2,P)^a0==Mod(-1,P),"P does not divide the proposed seed");
ck(a0%52==26,"half-order is not in the d=26 progression");
ck(Mod(2,2^26+1)^a0==Mod(-1,2^26+1),"d=26 does not divide the seed exponent");

print("Certified: v2(a)=1 excludes odd prime divisors 5..97, v3(a)>=3, and the seven-terminal local tree globally.");
