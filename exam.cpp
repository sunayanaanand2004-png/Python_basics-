#include <iostream>
using namespace std;

void findLeaders(int arr[], int N) {
    
    int leaders[N]; 
    int leaderCount = 0; 
    
   
    int maxRight = arr[N - 1]; 
    leaders[leaderCount++] = maxRight; 
    
    for (int i = N - 2; i >= 0; i--) {
        if (arr[i] > maxRight) {
            leaders[leaderCount++] = arr[i]; 
            maxRight = arr[i];
        }
    }
   
    for (int i = leaderCount - 1; i >= 0; i--) {
        cout << leaders[i] << " ";
    }
    cout << endl;
}

int main() {
    int arr[] = {4, 7, 1, 0};
    int N = 4;
    findLeaders(arr, N);
    return 0;
}