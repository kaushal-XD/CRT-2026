#include<stdio.h>
int main(){
    int a =5,*pi = &a;
    char b='x',*pc = &b;
    float c = 2.5 , *pf = &c;
    printf("pi prev addres = %u \n",pi);
    printf("pc prev addres = %u \n",pc);
    printf("pf prev addres = %u \n",pf);
    pi++;pc++;pf++;
    printf("pi new addres = %u \n",pi);//adress value incremented by 4
    printf("pc new addres = %u \n",pc);//adress value incremented by 1
    printf("pf new addres = %u \n",pf);//adress value incremented by 4
    return  0;// that is the size of varaible's address they store.
}