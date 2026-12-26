"""Save public results for other problems and the corresponding desk notes."""
import json
import subprocess
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlencode
from pathlib import Path
base = Path(__file__).parent
def get(host, params):
    url=host+'?'+urlencode(params)
    return json.loads(subprocess.check_output(['curl','-fsSL','--max-time','25','--retry','1',url]))
def wiki(q):
    hits=get('https://wiki.lefttosolve.com/api/search',dict(q=q,limit=60))['hits']
    return [h for h in hits if h['problemId'] and not h['private'] and h['status'] in ['proved','solved'] and '1052' not in h['problemId']]
def desk(p):
    return get('https://lefttosolve.com/api/desk/board',dict(problem=p))['notes']
def fetch(queries,fn,name):
    with ThreadPoolExecutor(4) as pool:
        data=dict(zip(queries,pool.map(fn,queries)))
    (base/name).write_text(json.dumps(data,ensure_ascii=False))
    return data
if __name__=='__main__':
    qs='parseval orthogonality roots_of_unity minkowski convex_body simultaneous_approximation discrete_fourier'.split()
    data=fetch(qs,wiki,'lattice_search.json')
    ps=list(dict.fromkeys(h['problemId'] for hits in data.values() for h in hits))
    print(len(ps),ps[:20],flush=True)
    desks=fetch(ps[:12],desk,'lattice_desks.json')
    for p,d in desks.items(): print(p,len(d))
