arr = [7,5,9,0,3,1,6,2,4,8]
# it sorts the list 'arr' from smalles to largest
#it builds the sorted part of the list on element at a time
pos = 1 #pos starts at 1 
while pos < 10: 
    scan = pos #scan moves backward through sorted part
    
    while scan > 0: 
        if arr[scan] < arr[scan - 1]:
            arr[scan], arr[scan - 1] = arr[scan - 1], arr[scan]
        #if the current number is smaller than the one before it, they swap 
        #This continues until the number is in the correct spot
        else:
            break
        scan -= 1
        
    pos += 1 #post moves forward and repeats
        
print(arr)
#key ideas:
#Uses loops.
#Swaps elements only when needed.
#Stops early if the number is already in the right place.
  
