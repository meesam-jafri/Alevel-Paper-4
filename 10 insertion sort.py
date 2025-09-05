arr = [8,9,7,0,2,5,1]

for pointer in range(1,len(arr)):
    hold = arr[pointer]
    holdpointer = pointer

    while holdpointer > 0 and arr[holdpointer-1] < hold:
        arr[holdpointer] = arr[holdpointer-1]
        holdpointer = holdpointer -1
    arr[holdpointer] = hold

print(arr)