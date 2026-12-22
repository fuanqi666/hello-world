#include <stdio.h>

int main(int argc, char *argv[]) {
    const char *name = (argc > 1) ? argv[1] : "World";
    printf("Hello, %s! (from C, compiled with love by Gemini ^-^)\n", name);
    return 0;
}
