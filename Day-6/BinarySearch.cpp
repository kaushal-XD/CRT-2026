#include<iostream>
using namespace std;

int binarySearch(int arr[],int size,int key){
    int low = 0;
    int high = size-1;
    int mid; 
    while (low <= high){
        mid = low + (high-low)/2 ;
        if (arr[mid] == key) return mid;
        else if (arr[mid] < key) low = mid +1;
        else high = mid - 1;
    }
    return -1;
};

int main(){
    int arr[] = {10,20,30,40,50,60,70,80,90,100 ,110};
    int size = sizeof(arr)/sizeof(arr[0]);
    int key = 26 ;
    int index = binarySearch(arr,size,key);
    if (index == -1) cout<<"key "<<key <<" not found in array."<<endl;
    else cout<<"key "<<key <<" found in array at index "<< index << endl;
    return 0;
}
