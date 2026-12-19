\\ Exact PARI/GP scan for intruders b^3 a^2 in the two unresolved
\\ one-square conic intervals from dec16-conic-convergents.log.
\\ Usage: printf 'B=1000000;read("erdos938/dec19-one-square-core-scan.gp")' | gp -q -f

if(type(B) != "t_INT", B = 1000000);
if(B < 1, error("core limit must be positive"));

intervals = [[1862432836458178953651410877227847123760905682926106369368098888,1862432836458178953651410877227857678448944968575496197467917312],[136333120111810097152785832796526315279107561701951410732999655739716800,136333120111810097152785832796526315456497438009137835856888934890210248]];

for(i=1,#intervals,L=intervals[i][1];U=intervals[i][2];hits=0;for(b=1,B,b3=b^3;a=sqrtint((U-1)\b3);value=a^2*b3;if(value>L,hits++;print("interval=",i," b=",b," a=",a," value=",value)));print("interval=",i," core_limit=",B," representations=",hits));
quit;
