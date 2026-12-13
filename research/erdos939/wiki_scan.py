"""Read-only public LTS declaration search following erdos938/wiki/scan.py."""
import json,subprocess,urllib.parse,concurrent.futures
base='https://wiki.lefttosolve.com/api/'
def fetch(path):
    return json.loads(subprocess.check_output(['curl','-fsSL','--retry','2',base+path]))
queries=['Erdos939','4-full','fourth powers','fourth_power','fourth power square','cyclotomic primitive divisor','primitive_odd_shift','many_primitive_factors','cyclotomic valuation','powerful sum','Zsigmondy','Fermat quartic','powerful numbers','elliptic divisibility','orderOf primitive','cyclotomic square','powerful coprime','abc radical','primitive divisor coprime','fourth powers sum','prime_divisor_order']
def search(q):
    return fetch('search?'+urllib.parse.urlencode(dict(q=q,status='proved',limit=50)))
if __name__=='__main__':
    found={}
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        for q,d in zip(queries,pool.map(search,queries)):
            for x in d['hits']:
                if x['status']=='proved':found.setdefault(x['id'],dict(x,queries=[]))['queries'].append(q)
            print(q,len(d['hits']),d['hasMore'],flush=True)
    json.dump(list(found.values()),open('wiki_hits.json','w'),ensure_ascii=False)
    json.dump(fetch('frontier/Erdos939.erdos_939'),open('wiki_frontier.json','w'),ensure_ascii=False)
