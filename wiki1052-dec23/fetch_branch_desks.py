import json,concurrent.futures,subprocess
qs='Erdos11.erdos_11.variants.two_pow_two Erdos11.erdos_11 Erdos977.erdos_977.variants.schinzel Superperfect.twoFivePerfect Mersenne.infinitely_many_mersenne_primes wp-lenstra-pomerance-wagstaff-conjecture Erdos1109.erdos_1109.variants.konyagin_upper oeis-a214016 oeis-a179113 Mersenne.new_mersenne_conjecture.variants.prime'.split()
def get(q):
 try:return json.loads(subprocess.check_output(['curl','-fsSL','--max-time','15','https://lefttosolve.com/api/desk/board?problem='+q]))['notes']
 except Exception:return []
with concurrent.futures.ThreadPoolExecutor(4) as pool:
 d=dict(zip(qs,pool.map(get,qs)))
json.dump(d,open('branch_desks.json','w'))
for k,v in d.items(): print(k,len(v),v[-1]['note'][:115] if v else '')
