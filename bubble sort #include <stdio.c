#include <stdio.h>

void main() {
	int arr [10] = {7,5,9,0,3,1,6,2,4,8};
	int na = sizeof(arr) / sizeof(arr[0]);
	int pos = 0;

	while (pos < 9) {
		int bubble = 0;

		while (pos + bubble < 9) {
			if (arr[bubble] > arr[bubble + 1]) {
				int temp = arr[bubble];
				arr[bubble] = arr[bubble + 1];
				arr[bubble + 1] = temp;
			}
			bubble += 1;
		}
		pos += 1;

	}
	int k = 0;
	while (k < na) {
		printf("%d ", arr[k]);
		k += 1;
	}
}