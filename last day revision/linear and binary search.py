
arr = [2,4,5,7,9,10,35,30]

def linear():
    global arr
    flag = False

    x = int(input('input a number: '))
    for i in range(len(arr)):
        if x == arr[i]:
            flag = True
            break
    if flag == True:
        print("Found")
    else:
        print('Not found')

def BinarySearch():
    global arr
    low = 0
    high = len(arr)-1
    mid = 0
    flag = False
    x = int(input('input a number :'))

    while low <= high:
        mid = (low+high)//2
        if arr[mid] == x:
            flag = True
            break
        elif arr[mid] > x:
            high = mid -1
        else:
            low = mid +1

    print(flag , mid)

BinarySearch()