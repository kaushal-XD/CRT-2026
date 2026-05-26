#include<stdio.h>
int main(){
int arr[5];
int odd=0;
int even=0;
for(int i=0;i<5;i++){
    printf("Enter a value of array arr[%d]:",i);
    scanf("%d",&arr[i]);
    if (arr[i]&1) odd++ ;
    else even++;
}

printf("No. of Even = %d\n", even);
printf("No. of Odd  = %d\n", odd);
return 0;
}