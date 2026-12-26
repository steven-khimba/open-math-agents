import json,subprocess,urllib.parse,concurrent.futures
def search(q):
    u='https://wiki.lefttosolve.com/api/search?'+urllib.parse.urlencode(dict(q=q,limit=60))
    s=subprocess.check_output(['curl','-fsSL','--retry','2','--max-time','20',u])
    hits=json.loads(s)['hits']
    return [h for h in hits if '1052' not in str(h['problemId']) and h['status'] in ['proved','solved'] and not h['private']]
qs='linear_forms|matveev|logarithmic_form|multiplicative_independence|dissociated|subset_sums|siegel_lemma|rank_bound|valuation_matrix|gcd_sum|linear_independence|determinant_bound|sparse_polynomial|height_gap|prime_support|primitive_set|divisor_graph|multiplicative_energy'.split('|')
with concurrent.futures.ThreadPoolExecutor(4) as pool:
    data=dict(zip(qs,pool.map(search,qs)))
json.dump(data,open('rank_search.json','w'),ensure_ascii=False)
for q,hs in data.items():
    print(q,len(hs),' '.join(dict.fromkeys(str(h['problemId']).split('.')[0] for h in hs))[:130])
