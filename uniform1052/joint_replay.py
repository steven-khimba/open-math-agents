"""Recompute the full unpaired certificate, checking saved outputs."""
import subprocess,sys
from pathlib import Path
if not __debug__:raise RuntimeError('Assertions required')
def replay(name,*args):
    out=subprocess.check_output([sys.executable,'-B',*args])
    if out!=Path(name+'.log').read_bytes():
        raise ValueError(f'output differs from {name}.log')
    print(name,out.decode().splitlines()[-1],flush=True)
replay('joint_two','joint_cut.py','2c')
replay('joint_cut','joint_cut.py','3c','4c','3f','4f','5f')
replay('joint_extended','joint_cut.py','5c','6c','7c','8c','9c','10c','6f','7f','8f','9f','10f')
replay('joint_binary','joint_binary.py')
replay('unpaired_two','unpaired_two.py')
