#include<stdio.h>
int main(){
int arr[5];
int maxi = arr[0];
int mini = arr[0];
for(int i=0;i<5;i++){
    printf("Enter a value of array arr[%d]:",i);
    scanf("%d",&arr[i]);
    if (arr[i]>maxi) maxi = arr[i];
    if (arr[i]<mini) mini = arr[i];
}

printf("max = %d\n", maxi);
printf("min = %d\n", mini);
return 0;
}