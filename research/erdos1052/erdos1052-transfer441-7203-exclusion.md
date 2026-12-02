# Binary transfers 441 and 7203 are impossible

For \(D=441=3^2 7^2\) or \(D=7203=3\cdot7^4\), put \(T=D/2^{\lfloor\log_2D\rfloor}\). The exact abundance of the simple rows in the binary group is \(A=T/(1+2^{-a})\). Neither 3 nor 7 can be a simple row there. The product of repeated outputs from visible simple rows divides \(D\), and the rest of the budget may be allocated to later rows or the seed.

The [exact replay](erdos1052-transfer441-7203-replay.py) excludes \([T-1/100,T)\) with no bound on binary terminals, roots, or residual width. It uses the [remaining-charge tail](erdos1052-transfer15-exclusion.md): beyond the boundary \(2^L-2\), the inverse-abundance deficit of unseen terminal paths is at most \((4+2\Omega(B))/2^L\) for remaining budget \(B\). The 441 search has 721 states, with largest horizon 4094, and the 7203 search has 95, with horizon 126. Omitting only 3 and 7 from simple candidates relaxes the actual binary forest because any other bases already appearing as residual rows must also be avoided.

The resulting gap implies \(2^a+1<100T\). But the compressed binary identity gives \(D\le2^a+1\), and in both cases \(D>100T\). This contradiction leaves no binary exponent to check.

```sh
python3 erdos1052-transfer441-7203-replay.py
```
