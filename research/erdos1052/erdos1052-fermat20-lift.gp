\\ Certified Fermat-factor residue tests for E1052.
\\ Each listed L comes from Mlucas docs/Fermat-testing.md.
allocatemem(268435456);
rows=[[14,116928085873074369829035993834596371340386703423373313],[15,1214251009],[15,2327042503868417],[15,168768817029516972383024127016961],[16,825753601],[16,188981757975021318420037633],[17,31065037602817],[17,7751061099802522589358967058392886922693580423169],[18,13631489],[18,81274690703860512587777],[19,70525124609],[19,646730219521],[19,37590055514133754286524446080499713]];
testrow(k,L)={my(s,m,factor_ok,cert,cert_ok,cross,same);s=valuation(L-1,2);m=(L-1)/2^s;factor_ok=(Mod(2,L)^(2^k)==Mod(-1,L));cert=primecert(L);cert_ok=(cert!=0&&primecertisvalid(cert));cross=(Mod(-3,L)^(2*m)!=Mod(1,L));same=(Mod(-15,L)^m!=Mod(1,L));if(!(factor_ok&&cert_ok&&cross&&same),error("Fermat lift certificate failed"));if(s>449,error("2-primary threshold exceeds established bound"));print(k," ",L," ",s," ",factor_ok," ",cert_ok," ",cross," ",same)};
print("k L s factor_ok cert_ok cross_obstruction same_obstruction");
for(i=1,#rows,testrow(rows[i][1],rows[i][2]));

for(k=14,19,if(sum(i=1,#rows,rows[i][1]==k)==0,error("Missing Fermat stage")));
indexdivisors=[17,3,727,5,3,347];for(i=1,6,if((1+i*2^20)%indexdivisors[i]!=0,error("Index witness failed")));
if(2^20*7340033+1!=7696582443009,error("Index bound failed"));
print("Six composite index witnesses verified; z>=7340033 and d>=7696582443009.");
