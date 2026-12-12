from pathlib import Path
def clean(s):
    return ''.join(s.split())
src = Path('Erdos393.lean').read_text()
ref = Path('Compare393.lean').read_text()
defn = 'noncomputable def f '+src.split('noncomputable def f ',1)[1].split('\n\n',1)[0]
if clean(defn) not in clean(ref):
    raise SystemExit('Width definition mismatch')
target = src.split('theorem erdos_393 : ',1)[1].split(' :=',1)[0]
if clean('theorem same : ('+target+') = (type_of% @Erdos393.erdos_393) := rfl') not in clean(ref):
    raise SystemExit('Reference signature mismatch')
finite = src.split('theorem finite_width_one : ',1)[1].split(' :=',1)[0]
if not finite.endswith('.Finite') or clean('theorem sameOne : ('+finite[:-7]+'.Infinite) = (type_of% @Erdos393.erdos_393.variants.infinitely_often_one) := rfl') not in clean(ref):
    raise SystemExit('Width-one signature mismatch')
print('Width definition, main signature and width-one set matched Compare393.lean.')
