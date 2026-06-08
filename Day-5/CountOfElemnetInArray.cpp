#include<iostream>
using namespace std;

int CountOfElemnet(int arr[], int size, int key){
    int ans = 0;
    for(int i = 0; i < size ; i++){
        if (key == arr[i]) ans++;
    }
    if (ans) return ans;
    else return -1;
}

int main(){
    int arr[] = {2,3,55,3,44,6,9,7,15,24,6,9};
    int key = 6;
    int size = sizeof(arr)/sizeof(arr[0]) ;
    int ans = CountOfElemnet(arr,size,key);
    if (ans != -1){
        cout<<"Element found, count = "<<ans<<endl;
    }
    else {
        cout<<"Element found  not found "<<endl;
    }
}