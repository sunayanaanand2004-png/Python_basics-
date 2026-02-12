// #include <iostream>
// using namespace std;

// int findLastOccurrence(int arr[], int N, int target) {
//     for (int i = N - 1; i >= 0; i--) {
//         if (arr[i] == target) {
//             return i;
//         }
//     }
//     return -1;
// }

// int main() {
//     int N = 7, target = 13;
//     int arr[] = {3, 4, 13, 13, 13, 20, 40};
//     cout << findLastOccurrence(arr, N, target) << endl; // Output: 4

//     target = 60;
//     cout << findLastOccurrence(arr, N, target) << endl; // Output: -1
//     return 0;
// }/
// #include <iost

// void findLeaders(int arr[], int N) {
//     int maxRight = arr[N - 1]; // Last element is always a leader
//     cout << maxRight << " ";
    
//     for (int i = N - 2; i >= 0; i--) {
//         if (arr[i] > maxRight) {
//             cout << arr[i] << " ";
//             maxRight = arr[i];
//         }
//     }
//     cout << endl;
// }

// int main() {
//     int arr[] = {4, 7, 1, 0};
//     int N = 4;
//     findLeaders(arr, N); // Output: 7 1 0
//     return 0;
// }