#include <stdio.h>

void main() {
	int arr[10] = {7,5,9,0,3,1,6,2,4,8};
	int na = sizeof(arr) / sizeof(arr[0]);
	int pos = 1;
	while (pos < 10) {
		int scan = pos;

		while (scan > 0) {
			if (arr[scan] < arr[scan - 1]) {
				int temp = arr[scan];
				arr[scan] = arr[scan - 1];
				arr[scan-1] = temp;
			}
			else {
				break;
			}
			scan -= 1;

		}
		pos += 1;

	}
	int k = 0;
	while (k < na) {
		printf("%d ", arr[k]);
		k += 1;
	}
}
