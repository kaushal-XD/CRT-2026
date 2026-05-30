#include<stdio.h>
int main(){
    int i ;
    int j ;
    for (i=1,j=5 ; i < 6 , j > 0 ; i++,j--){
        if( i == 3 || j == 3){
            continue;}
        printf("%d %d\n", i,j);
        }
    }

