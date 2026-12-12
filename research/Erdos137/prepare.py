"""Generate the Lean 4.34 project using a pinned OpenAI checkout."""
import sys,shutil,re,subprocess
from pathlib import Path
src=Path(sys.argv[1]).resolve()
rev='0a7d702ba75db81ba09de7600adeefcd637588c1'
assert subprocess.check_output(['git','-C',src,'rev-parse','HEAD'],text=True).strip()==rev
for f in Path("modules.txt").read_text().splitlines():
    p=Path(f).relative_to('lean')
    p.parent.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(src/f,p)
