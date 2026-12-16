#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
__attribute__((naked, used)) void gadget_pop_ebx(void) { __asm__("pop %ebx; ret"); }
__attribute__((noinline, used)) void secure(void) { system("echo local lab"); }
__attribute__((noinline)) void vulnerable(void) { char input[64]; puts("input:"); gets(input); }
int main(void) { setvbuf(stdout, NULL, _IONBF, 0); vulnerable(); exit(0); }
