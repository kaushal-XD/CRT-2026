#include<stdio.h>
int main(){
int arr[5];
for(int i=0;i<5;i++){
    printf("Enter a value of array arr[%d]:",i);
    scanf("%d",&arr[i]);
}
printf("array :\n");
for(int i=0;i<5;i++){
    printf("%d\t",arr[i]);
}
int reverse[5];
for(int i=0;i<5;i++){
    reverse[4-i] = arr[i];
}
printf("\nReversed array :\n");
for(int i=0;i<5;i++){
    printf("%d\t",reverse[i]);
}
return 0;
}