#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
__attribute__((noinline)) void win(void) { system("/bin/sh"); }
__attribute__((noinline)) void vulnerable(void) { char input[64]; puts("input:"); gets(input); }
int main(void) { setvbuf(stdout, NULL, _IONBF, 0); vulnerable(); exit(0); }

