import json,subprocess,urllib.parse,concurrent.futures
def search(q):
    u='https://wiki.lefttosolve.com/api/search?'+urllib.parse.urlencode(dict(q=q,limit=60))
    s=subprocess.check_output(['curl','-fsSL','--retry','2','--max-time','20',u])
    hits=json.loads(s)['hits']
    return [h for h in hits if '1052' not in str(h['problemId']) and h['status'] in ['proved','solved'] and not h['private']]
qs='Mersenne|orderOf_two|ord_two|orderOf_dvd|primitive_root|powers_of_two|sum_two_powers|binary_expansion|additive_energy|sum_product|Sidon|multiplicative_subgroup|exponential_sum|large_sieve|disjoint_paths|prime_pairs|sum_of_powers|order_mod|shifted_prime|two_powers|sparse_polynomial|prime_divisors|prime_factors|sieve_bound|power_residue'.split('|')
with concurrent.futures.ThreadPoolExecutor(4) as pool:
    data=dict(zip(qs,pool.map(search,qs)))
json.dump(data,open('branch_search.json','w'),ensure_ascii=False)
for q,hs in data.items():
    print(q,len(hs),' '.join(dict.fromkeys(str(h['problemId']).split('.')[0] for h in hs))[:130])
