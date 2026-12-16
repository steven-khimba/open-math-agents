"""Read-only searches of the public LTS declaration index."""
import json,subprocess,urllib.parse,pathlib
base='https://wiki.lefttosolve.com/api/'
def fetch(path):
    return json.loads(subprocess.check_output(['curl','-fsSL','--retry','2',base+path]))
if __name__=='__main__':
    found={}
    for query in ['powerful','powerful numbers consecutive','powerful gap','powerful square','powerful factorization','squarefull','Nat.Powerful','consecutive squares','square gap','pell square','pell chebyshev','radical powerful','abc gap','squarefree cube','powerful arithmetic progression','isSquare between','sq_lt_sq_succ','between_squares']:
        d=fetch('search?'+urllib.parse.urlencode(dict(q=query,status='proved',limit=50)))
        for x in d['hits']:
            if x['status']!='proved':continue
            found.setdefault(x['id'],dict(x,queries=[]))['queries'].append(query)
        print(query,len(d['hits']),d['hasMore'],flush=True)
    (pathlib.Path(__file__).parent/'results.json').write_text(json.dumps(list(found.values()),ensure_ascii=False))
