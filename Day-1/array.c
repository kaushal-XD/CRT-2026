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
return 0;
}