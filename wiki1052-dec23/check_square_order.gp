oddpartlocal(x)=x/2^valuation(x,2)
cost(A)={my(Q=factor(oddpartlocal(A)),v=1);for(i=1,matsize(Q)[1],if(!isprime(Q[i,1]),error("factor"));v*=oddpartlocal(Q[i,1]^Q[i,2]+1));return(v)}
{
pairs=0;rows=0;stages=0;distinct=0; low=0;
forprime(q=3,401,for(f=1,24,for(g=1,24,
  if(oddpartlocal(q^(f+g)+1)<oddpartlocal(q^f+1)*oddpartlocal(q^g+1),error("product"));
  pairs++
)));
forprime(s=3,23,forstep(p=3,501,2,
 if(s^2*log(p)/log(2)>215,break);
 if((p+1)%s==0,next);
 F=(p^s+1)/(p+1); G=(p^(s^2)+1)/(p^s+1);
 if(cost(p^(s^2)+1)<cost(p+1)*cost(F)*cost(G),error("cost"));
 b=max(valuation(p+1,2),valuation(p-1,2));
 if(valuation(F+1,2)==b+1 && F%4==3 && p%4==3 && s%4==3,
   if(cost(F)*2^b<s,error("witness"));low++
 );
 for(i=1,2,
   d=s^i; D=znorder(Mod(2,d)); M=if(i==1,s,s^2-s);
   A=if(i==1,F,G); Q=factor(A); N=matsize(Q)[1];
   if(!issquarefree(A),next);
   den=p^M; num=if(i==1,p+1,1)*prod(j=1,N,Q[j,1]+1);
   V=List();
   for(j=1,N,
     q=Q[j,1]; if((q-1)%(2*d),error("order"));
     if(logint(q,2)<D,
       u=oddpartlocal(q+1);
       if(setsearch(Set(V),u),error("repetition"));listput(V,u);distinct++
     );
     if(num==den,error("equality"));
     if(abs(num-den)*q*if(i==2,p^s,1)>4*(N+1)*den*(if(i==2,p^s+q,1)),error("prefix"));
     if(i==2 && (num*(p^s+1)<=den*p^s || (num*(p^s+1)-den*p^s)*q>4*(N+1)*den*p^s),error("adjusted"));
     num=num*q/(q+1);stages++
   );
   if(i==1 && num!=p^s+1,error("end1"));
   if(i==2 && num*(p^s+1)!=p^(s^2)+1,error("end2"))
 );
 rows++
));
print(pairs," supermultiplicativity checks, ",rows," square rows, ",stages," prefixes, ",distinct," factors within order, ",low," low witnesses")
}
quit
