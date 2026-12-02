\\ Self-contained certificate for the fixed 36-row local forest.
ck(x,msg)=if(!x,error(msg));
W(r,n)={my(F=factor(n),s=0,p,e);for(i=1,matsize(F)[1],p=F[i,1];e=F[i,2];ck(isprime(p),"nonprime recursive factor");s+=e*wp(r,p));s};
wp(r,p)={if(p==2,return(r==2));(p==r)+W(r,p+1)};

ps=[5,7,11,13,19,37,43,47,73,103,127,257,383,751,823,1531,3061,4111,6007,6121,8191,8221,12241,97927,120157,131071,524287,1048573,4194271,4209151,33554167,33673207,61520383,1073733343,2147477503,4261412863];
ce=[1,0,1,0,0,0,0,1,0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0];
cp=[1,1,1,7,5,19,11,1,37,13,1,43,1,47,103,383,1531,257,751,3061,1,4111,6121,12241,73*823,1,1,524287,131071,8221,4194271,4209151,120157,33554167,1048573,127];
children=[7,5,19,11,37,13,43,47,103,383,1531,257,751,3061,4111,6121,12241,73,823,524287,131071,8221,4194271,4209151,120157,33554167,1048573,127];

ck(#ps==36 && #ce==#ps && #cp==#ps,"wrong row-vector length");
for(i=1,#ps,ck(isprime(ps[i]),"row is not proven prime"));
for(i=1,#ps,for(j=i+1,#ps,ck(ps[i]!=ps[j],"duplicate row")));
for(i=1,#children,{
  ck(sum(j=1,#ps,ps[j]==children[i])==1,"child missing from rows");
  ck(sum(j=1,#children,children[j]==children[i])==1,"child supplied twice")
});
bs=vector(#ps,i,valuation(ps[i]+1,2));
for(i=1,#ps,ck(ps[i]+1==2^bs[i]*3^ce[i]*cp[i],"wrong successor identity"));
ck(sum(i=1,#ps,ce[i])==5,"wrong total 3-charge");
ck(sum(i=1,#ps,bs[i])==179,"wrong dyadic cost");
ck(sum(i=1,#ps,cp[i]==1)==9,"wrong terminal count");

roots=select(p->sum(j=1,#children,children[j]==p)==0,ps);
expected_roots=[6007,8191,97927,33673207,61520383,1073733343,2147477503,4261412863];
ck(roots==expected_roots,"wrong seed roots");
R=prod(i=1,#roots,roots[i]); U=sum(i=1,#ps,bs[i]);
A=prod(i=1,#ps,(ps[i]+1)/ps[i]); T=243/128;
expected_A=186198208215205496290539163798762565809676803345307664384/98079714615452879682088192461946826525774658109379444713;
expected_gap=8746237558417802011470422124611092379824024107/12554203470777968599307288635129193795299156238000568923264;
ck(A==expected_A && T-A==expected_gap && A<T,"wrong abundance or gap");
ck(R-(2^(U+7)+1)==35992747153982724327038774175354289628905448,"wrong seed deficit");
ck(W(3,2^62+1)==10 && W(5,2^62+1)==4,"wrong divisor-layer weights");
ck(186==3*62,"wrong forced exponent layer");
print("nine-terminal D=243 local near miss verified");
