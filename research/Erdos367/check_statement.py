"""Ensure the comparison uses the exact definition and signature shipped here."""
from pathlib import Path
def normal(s):
    return ''.join(s.split())
definition = Path("Consequences.lean").read_text().split("noncomputable def Erdos367.B ",1)[1].split("\n\n",1)[0]
proof = Path("Erdos367.lean").read_text().split("theorem erdos_367.parts.i : ",1)[1].split(" :=",1)[0]
compare = Path("Compare367.lean").read_text()
if normal("noncomputable def B "+definition) not in normal(compare):
    raise SystemExit('Powerful part definition mismatch')
if normal("theorem same : ("+proof+") = (type_of% @Erdos367.erdos_367.parts.i) := rfl") not in normal(compare):
    raise SystemExit('Reference signature mismatch')
print('Exact B definition and theorem signature matched Compare367.lean')
