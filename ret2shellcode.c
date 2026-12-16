#include <stdio.h>
#include <unistd.h>
__attribute__((noinline)) void vulnerable(void) { char input[64]; printf("input at %p\n", (void *)input); puts("input:"); gets(input); }
int main(void) { setvbuf(stdout, NULL, _IONBF, 0); vulnerable(); return 0; }
