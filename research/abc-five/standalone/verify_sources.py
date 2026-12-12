from pathlib import Path
from hashlib import sha256
rows=Path('sources.sha256').read_text().splitlines()
if len(rows)!=507: raise ValueError('Expected 507 OpenAI sources')
for row in rows:
    digest,name=row.split('  ',1)
    if sha256(Path(name).read_bytes()).hexdigest()!=digest: raise ValueError(name)
print('Verified all 507 OpenAI sources')
