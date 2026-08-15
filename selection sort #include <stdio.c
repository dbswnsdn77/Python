#include <stdio.h>

void main()
{
    int arr [10] = {3,7,5,6,4,2,9,1,8,10};
    int na = sizeof(arr) / sizeof(arr[0]);
    int i = 0;
    while (i < 10) {
        int select = i;

        int j = i + 1;
        while (j < (na)) {
            if (arr[j] < arr[select]) {
                select = j;
            }
            j += 1;
        }
        int temp = arr[select];
        arr[select] = arr[i];
        arr[i] = temp;
        i += 1;
    }
    
    int k = 0;
	while (k < na) {
		printf("%d ", arr[k]);
		k += 1;
	}
}