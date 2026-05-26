#include<stdio.h>
int main(){
int arr[5];
int sum = 0;
for(int i=0;i<5;i++){
    printf("Enter a value of array arr[%d]:",i);
    scanf("%d",&arr[i]);
    sum += arr[i];
}
printf("Sum = %d", sum);
return 0;
}