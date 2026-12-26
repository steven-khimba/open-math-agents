import json,subprocess,urllib.parse,concurrent.futures
def search(q):
    u='https://wiki.lefttosolve.com/api/search?'+urllib.parse.urlencode(dict(q=q,limit=60))
    s=subprocess.check_output(['curl','-fsSL','--retry','2','--max-time','20',u])
    hits=json.loads(s)['hits']
    return [h for h in hits if '1052' not in str(h['problemId']) and h['status'] in ['proved','solved'] and not h['private']]
qs='Zsigmondy|Egyptian|Kraft|antichain|entropy|carry|lacunary|irrationality|primitive_divisor|covering_system|disjoint_congruence|sunflower|density_increment|smooth|SUnit|unit_fraction|gap_principle|reciprocal_sum|product_plus|binary_weight|popcount|finite_descent|vieta|discharging|cyclotomic|sparse_digit|largest_prime_factor|multiplicative_order|pigeonhole|telescoping_product'.split('|')
with concurrent.futures.ThreadPoolExecutor(4) as pool:
    data=dict(zip(qs,pool.map(search,qs)))
json.dump(data,open('cross.json','w'),ensure_ascii=False)
for q,hs in data.items():
    print(q,len(hs),' '.join(dict.fromkeys(str(h['problemId']).split('.')[0] for h in hs))[:130])
