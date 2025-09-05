arr = [3,2,5,1,6,3,8,3,7,4,8,100,0]

def BubbleSort():
    global arr
    for x in range(len(arr)-1):
        for y in range(len(arr)-x -1):
            if arr[y] > arr[y+1]:
                temp = arr[y]
                arr[y] = arr[y+1]
                arr[y+1] = temp
    
    print(arr)

def InsertionSort():
    global arr
    for pointer in range(1,len(arr)):
        hold = arr[pointer]  #saving second item in hold
        holdpointer = pointer  #saving pointer of current pointer in holdpointer else loop will get destroyed bcz of change in "pointer"


        #check if we are at the 1st item and previous item is smaller than hold
        #if yes we swap, this overwrites the numbers
        while holdpointer>0 and arr[holdpointer-1] < hold:
            arr[holdpointer] = arr[holdpointer-1]
            holdpointer-=1

        #finally we found the correct position for our hold and we put it here
        arr[holdpointer] = hold
    print(arr)



InsertionSort()