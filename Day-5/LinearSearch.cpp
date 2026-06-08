#include<iostream>
using namespace std;

int linearsearch(int arr[], int size, int key){
    for(int i = 0; i<size ; i++){
        if (key == arr[i]) return i;
    }
    return -1;
}

int main(){
    int arr[] = {2,3,55,3,44,6,9,7,15,24,6,9};
    int key = 15;
    int size = sizeof(arr)/sizeof(arr[0]) ;
    int ans = linearsearch(arr,size,key);
    if (ans != -1){
        cout<<"Element found at index "<<ans<<endl;
    }
    else {
        cout<<"Element found  not found "<<endl;
    }
}