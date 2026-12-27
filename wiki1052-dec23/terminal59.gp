for(j=1,2,x=2^(132049+j)-2^(j+1)+1; r=lift(Mod(2,x)^(x-1)); print(j," ",r==1," ",r%1000000007);if(r!=1,break))
quit
