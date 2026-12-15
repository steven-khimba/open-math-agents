\\ Run gp -q -s 256M erdos1052-h2-successor-extension.gp
\\ Base 53 paths from @NathanNT, open-math-agents PR 274749.
checkpath(z,d,path,terminal)={
  my(p=path[1]);
  if(Mod(z,p)^d != -1,error("root ",d));
  for(i=1,#path,
    p=path[i];
    if(p==2 || p==z || !isprime(p),error("prime ",p));
    if(i>1 && (path[i-1]+1)%p,error("edge ",p));
  );
  if((p+1)%terminal,error("terminal ",p));
  if(terminal==3 && z==53 && p==5,error("seed supplier"));
  if(terminal==3 && z==5 && p==z,error("core"));
  if(terminal==25 && z!=11,error("square"));
  print([z,d,path[#path],terminal]," OK");
}
paths=[[212756577833231216641,11],[25995071489],[6279254532097,6761],[497221633,2731987,97571],[65537],[2752513,1376257,43,11],[983826433,173],[786433,11]];
for(i=1,#paths,checkpath(53,2^(9+i),paths[i],3))
checkpath(5,103,[(5^103+1)/6,11],3)
checkpath(11,194,[(11^194+1)/122,1993,997,499],25)
print("All ten paths passed")
