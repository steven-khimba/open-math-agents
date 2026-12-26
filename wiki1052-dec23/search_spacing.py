import json,subprocess,urllib.parse,concurrent.futures
def search(q):
    u='https://wiki.lefttosolve.com/api/search?'+urllib.parse.urlencode(dict(q=q,limit=60))
    s=subprocess.check_output(['curl','-fsSL','--retry','2','--max-time','20',u])
    hits=json.loads(s)['hits']
    return [h for h in hits if '1052' not in str(h['problemId']) and h['status'] in ['proved','solved'] and not h['private']]
qs='packing_bound|spacing_bound|large_gap|separated_set|disjoint_intervals|pigeonhole_gap|lower_bound_prod|sum_distances|three_distance|irrationality_measure|continued_fraction|geometric_decay|smooth_numbers|lattice_points|divisor_chain|prime_power_divisor|primitive_divisor|log_separation|linear_form|pairwise_coprime'.split('|')
with concurrent.futures.ThreadPoolExecutor(4) as pool:
    data=dict(zip(qs,pool.map(search,qs)))
json.dump(data,open('spacing_search.json','w'),ensure_ascii=False)
for q,hs in data.items():
    print(q,len(hs),' '.join(dict.fromkeys(str(h['problemId']).split('.')[0] for h in hs))[:130])
