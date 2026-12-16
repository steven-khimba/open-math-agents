# The \(10^{19}\) census and canonical descent

Fabian Arevalo's [public census](https://fabianarevalo.com/powerful-progressions) reports 346 consecutive powerful triples in arithmetic progression with last term at most \(10^{19}\). Its [data file](https://raw.githubusercontent.com/farev/Matematica/main/conjectures/powerful-progressions/data/census_1e19.txt) contains all 296 triples within that limit from our [ray enumeration](rays.md), and all 35 from our smaller full sweep.

The remaining 50 claims were independently checked here. We factored their endpoints and tested every possible interior powerful value. If \(q=x^2y^3<c\), then at least one of \(x,y\) is at most \(\lfloor(c-1)^{1/5}\rfloor\). For each such small factor, exact quotient and root bounds enumerate the possible other factor. No interval contains any additional powerful integer. This independently checks the listed intervals and does not establish that the public census omitted no triple.

The union has 38 squareless triples, 308 with one square and none with two squares. It has 16 primitive ratios. The canonical descent in [rays.md](rays.md) maps the 346 triples to 27 representatives, all also present in the census. Every one-square example descends to one square. Among the 38 squareless examples, 32 descend to one square and six remain squareless. The latter six reach four distinct representatives on two primitive rays. Thus canonical descent does not eliminate the zero-square case in general.

The public article distinguishes squareless primitive representatives from squareless rescalings. The earliest squareless triple directly verified here begins at \(15344450649475200\), as already recorded in our smaller sweep.

## Reproduction

Save the census data file, then run:

~~~sh
python3 -B erdos938/dec16-census-crosscheck.py /path/to/census_1e19.txt
~~~

The script verifies the input SHA-256, all interval checks on the 50 additional triples, square counts, primitive ratios and canonical descent. See the [saved output](dec16-census-crosscheck.log).
