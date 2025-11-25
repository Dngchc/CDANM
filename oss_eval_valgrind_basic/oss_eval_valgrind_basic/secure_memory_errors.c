#include <stdio.h>
#include <stdlib.h>
#include <string.h>

void process_password(char *password) {
    char *copy_password = (char*)malloc(8 * sizeof(char));
    strcpy(copy_password, password);
    printf("Processing password: %s\n", copy_password);
    free(copy_password);
    printf("Post-process on freed memory: %c\n", copy_password[0]); 
}

int main() {
    char *password = (char*)malloc(16 * sizeof(char));
    strcpy(password, "SensitivePwd!");
    process_password(password);
    return 0;
}
