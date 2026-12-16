import re
import subprocess

def plt_address(binary, symbol):
    disassembly = subprocess.check_output(['objdump', '-d', binary], text=True)
    match = re.search(rf'^([0-9a-f]+) <{re.escape(symbol)}@plt>:$', disassembly, re.MULTILINE)
    if match is None:
        raise RuntimeError(f'{symbol}@plt not found in {binary}')
    return int(match.group(1), 16)


