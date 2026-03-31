arr = [7,5,9,0,3,1,6,2,4,8,]

pos = 0
while pos < 9:
    bubble = 0

    while pos + bubble < 9:
        if arr[bubble] > arr[bubble + 1]:
            arr[bubble], arr[bubble + 1] = arr[bubble + 1], arr[bubble]
        bubble += 1

    pos += 1

print(arr) 
