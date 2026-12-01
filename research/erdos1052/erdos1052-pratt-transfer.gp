W(r,n)={my(m,p,e,s=0); if(n==1,return(0)); m=factor(n); for(i=1,matsize(m)[1],p=m[i,1];e=m[i,2];if(!isprime(p),error("nonprime factor"));if(p==2,s+=e*(r==2),s+=e*((r==p)+W(r,p+1)))); return(s)};
kept=List(); for(a=1,80,n=2^a+1;if(W(2,n)==a+3&&W(3,n)==5,listput(kept,a)));print(Vec(kept));if(Vec(kept)!=[14,20,25],error("unexpected candidates"));
if(2^14+1!=5*29*113 || 29+1!=2*3*5,error("a14 witness"));
if(2^20+1!=17*61681 || 61681+1!=2*30841 || 30841+1!=2*7*2203 || 2203+1!=4*19*29 || 19+1!=4*5 || 29+1!=2*3*5,error("a20 witness"));
if(2^25+1!=3*11*251*4051 || 4051+1!=4*1013 || 1013+1!=2*3*13^2,error("a25 witness"));
for(i=1,# [5,29,113,17,61681,30841,7,2203,19,3,11,251,4051,1013,13],if(!isprime([5,29,113,17,61681,30841,7,2203,19,3,11,251,4051,1013,13][i]),error("nonprime witness")));
only=List(); for(a=1,80,if(W(2,2^a+1)==a+3,listput(only,a))); if(Vec(only)!=[14,18,20,21,22,23,25,30],error("unexpected W2-only candidates"));
print("Pratt weights and all three supply-collision witnesses verified.");
