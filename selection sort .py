arr = [3,7,5,6,4,2,9,1,8,10]
i = 0
while i < 10:
    select = i
    
    j = i + 1
    while j < len(arr):
        if arr[j] < arr[select]:
            select = j
        j += 1
    arr[select], arr[i] = arr[i], arr[select]
    
    i += 1
    
print(arr)


