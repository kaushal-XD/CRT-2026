#include<stdio.h>
int main(){
    char str[] = "";
    if(printf("%s",str))
        printf("if block executed");
    else 
        printf("else is executed");
    return 0;

}