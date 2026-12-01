# Predecessors of a high-cost simple residual row

Let q be a simple residual prime of dyadic cost at least two. Then q does not divide the binary transfer T. Its incoming q must therefore come from a different residual row p^e. Since q is 3 modulo 4, e cannot be even: if q divides p^(2m)+1, the order of p modulo q is divisible by 4, contradicting q-1 being 2 modulo 4.

If e=1 then p is also simple and is absent from T. Its different residual supplier is a third row. This supplier cannot be q because q+1 is smaller than p+1, and p+1 is a positive even multiple of q. If e>=3 and p+1 has an odd factor, there is again a third residual base. If q does not divide p+1, any odd factor of p+1 differs from q. Otherwise put S=(p^e+1)/(p+1). For odd e, LTE gives v_q(S)=v_q(e); S is odd and strictly greater than e, so S has a prime factor r other than q. Any such r is different from p and must be a residual base, because binary-group bases are already supplied to their exact capacities.

Consequently, a residual group with only two rows and a simple row of cost >=2 consists of a Mersenne prime p to an odd prime exponent e and a simple Mersenne prime q. All supplies to q come from p^e, so p^e+1=(p+1)q. If q+1 had an odd factor, it could only be p, yet q=(p^e+1)/(p+1) is 1 modulo p, and q+1 is 2 modulo p. Thus q+1 is a power of 2. Finally, Zsigmondy's theorem gives a distinct odd primitive prime divisor of p^d+1 for each d>1 dividing e. Every such divisor must equal q, so e has at most one divisor greater than 1 and is prime.

Write p=2^t-1 and q=2^c-1. Since e>=3, q>p and c>t. Reducing the quotient q=(p^e+1)/(p+1) modulo 2^t gives q ≡ e (mod 2^t), hence e ≡ -1 (mod 2^t). In particular e>=p. Also q ≡1 (mod p) gives 2^(c-1) ≡1 (mod p). The order of 2 modulo p is t, so t divides c-1. For p>=7, e ≡7 (mod 8). The case p=3,e=3,q=7 supplies an exact two-row residual balance with T=27 and total cost 5; that transfer is excluded by a separate argument. The general Mersenne-constrained family is not ruled out here.

The primality of e also follows without a primitive-divisor theorem. If e=uv with odd u,v>1, then both (p^u+1)/(p+1) and (p^e+1)/(p^u+1) are odd integers greater than one. Their product is q, contradicting its primality. The earlier conclusion that p+1 is a power of two is used to establish the displayed quotient equality.

## Congruence restrictions on the two-row family

The case p=3 has only e=3 and q=7. Here 3^e+5=2^(c+2). Since q=2^c−1 is prime and exceeds p, c is an odd prime. For c≥5, reduction modulo 64 gives 3^e≡−5, hence e≡11 modulo 16. Reduction modulo 17 then makes the left side 12, whereas an odd power of 2 is 2, 8, 15 or 9. Thus c=3, e=3. The cited transfer-27 exclusion rules out this residual configuration in an actual solution.

For p=2^t−1 with t≡3 modulo 4, p≥7 and c is an odd prime larger than t. The earlier congruence e≡−1 modulo 2^t gives e≡3 modulo 4. In the equation p^e+2^t+1=2^(t+c), reduction modulo 5 makes the left side 2. Thus t+c≡1 modulo 4 and c≡2 modulo 4, impossible for an odd prime. Consequently an actual two-row example with a high-cost simple row would require the Mersenne exponent t to be a prime congruent to 1 modulo 4. This condition does not exclude that remaining family.

## Further modular restrictions

For p=2^t−1>3, t and c are odd primes and e≡−1 modulo 2^t. Let F be one of 65537, 274177 or 5704689200685129054721, whose respective orders of 2 are 32, 128 and 256. When t is at least the 2-adic logarithm of that order, put u=2^t modulo F. As t is odd, u is not 1. Reducing p^e+2^t+1=2^(t+c) modulo F gives 2^(t+c)=u²/(u−1). The [finite modular verifier](erdos1052-two-row-modular.py) checks primality of each modulus with PARI/GP, its order, and all odd residues of t. The only possible pairs (t,c) modulo the respective orders are (1,1) and (−1,order/2). Since c is an odd prime exceeding t, only (1,1) survives. The moduli successively exclude t=5 and t=7 and force t≡c≡1 modulo 256 for t≥8. The next candidate t=257 is excluded by the proper divisor 535006138814359 of 2^257−1; t=513 is composite. Hence t≥769.

There are further exact restrictions. Reduction modulo p+2=2^t+1 gives 2^c≡2^e. The order of 2 modulo p+2 is 2t, and c≡1 modulo t with c,e odd. Hence e≡1 modulo 2t, in addition to e≡−1 modulo 2^t. At p≥31, reduction modulo 5 gives c≡1 modulo 4. Write c=1+tu. Reduction of 2^c≡2 modulo p² gives 2u≡−1 modulo p, and t≡1 modulo 4 forces u≡0 modulo 4. Since p≡7 modulo 8, the least possible u is (7p−1)/2. Finally q<(2^t)^(e−1) gives u≤e−2, and the next allowed e≡−1 modulo p+1 is at least 4p+3.

The order of 2 modulo a Mersenne prime p=2^t−1 is t. Thus, for t odd, p cannot divide 2^a+1 and cannot receive transfer directly from the binary origin. The binary group can also send transfer from its simple descendants, so this direct-recipient exclusion does not eliminate the remaining family.
