#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
__attribute__((naked, used)) void gadget_pop_eax(void) { __asm__("pop %eax; ret"); }
__attribute__((naked, used)) void gadget_pop_ebx(void) { __asm__("pop %ebx; ret"); }
__attribute__((naked, used)) void gadget_pop_ecx(void) { __asm__("pop %ecx; ret"); }
__attribute__((naked, used)) void gadget_pop_edx(void) { __asm__("pop %edx; ret"); }
__attribute__((naked, used)) void gadget_int80(void) { __asm__("int $0x80; ret"); }
const char shell_path[] = "/bin/sh";
__attribute__((noinline)) void vulnerable(void) { char input[64]; puts("input:"); gets(input); }
int main(void) { setvbuf(stdout, NULL, _IONBF, 0); vulnerable(); return 0; }
