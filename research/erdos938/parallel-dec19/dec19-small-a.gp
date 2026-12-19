\\ Complementary exact scan of a^2 b^3. Read the endpoints from the same
\\ convergent list as the core test. The additional row is a positive control.
checkrow(L,U,A) = {
  my(hits=0,a2,b,z);
  for(a=1,A,
    a2=a*a;
    b=sqrtnint((U-1)\a2,3);
    z=a2*b^3;
    if(z>L,hits++;print("a=",a," b=",b," value=",z))
  );
  print("left=",L," a_limit=",A," hits=",hits);
  return(hits)
};
if(checkrow(107,109,20)!=1,error("failed 108 = 2^2 * 3^3 control"));
checkrow(1862432836458178953651410877227847123760905682926106369368098888,1862432836458178953651410877227857678448944968575496197467917312,10000000);
checkrow(136333120111810097152785832796526315279107561701951410732999655739716800,136333120111810097152785832796526315456497438009137835856888934890210248,10000000);
quit;
