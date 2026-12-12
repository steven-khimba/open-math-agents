"""Verify the bundled abc sources offline or against the upstream Git trees."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

revision = '0a7d702ba75db81ba09de7600adeefcd637588c1'
root = Path(__file__).resolve().parent
entries = dict(line.split('  ', 1)[::-1] for line in (root / 'sources.sha256').read_text().splitlines())
actual = {str(f.relative_to(root)) for f in (root / 'OAI').rglob('*.lean')}
if len(entries) != 507 or actual != set(entries):
    raise SystemExit('Unexpected source inventory')
for name, digest in entries.items():
    if hashlib.sha256((root / name).read_bytes()).hexdigest() != digest:
        raise SystemExit('Unexpected SHA-256 for ' + name)
print('Verified all 507 bundled Lean files against sources.sha256.')

def verify_tree(ref, names, recursive=False):
    # The full GitHub repository tree exceeds the recursive API response limit.
    url = 'repos/openai/math/git/trees/' + ref + ('?recursive=1' if recursive else '')
    tree = json.loads(subprocess.check_output(['gh', 'api', url]))
    if tree['truncated']:
        if not recursive:
            raise SystemExit('Incomplete Git tree at ' + ref)
        return verify_tree(ref, names)
    objects = {row['path']: row['sha'] for row in tree['tree']}
    groups = {}
    for path, local in names.items():
        if not recursive and '/' in path:
            folder, child = path.split('/', 1)
            groups.setdefault(folder, {})[child] = local
            continue
        data = (root / local).read_bytes()
        oid = hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()
        if objects.get(path) != oid:
            raise SystemExit('Git object mismatch for ' + local)
    for folder, children in groups.items():
        verify_tree(objects[folder], children, folder not in ('lean', 'OAI', 'NumberTheory'))

if sys.argv[1:] == ['--upstream']:
    verify_tree(revision, {'lean/' + name: name for name in entries})
    print('All 507 Git blobs match openai/math at ' + revision + '.')
