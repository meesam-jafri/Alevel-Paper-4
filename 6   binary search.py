NumList = [2 ,4, 6, 8, 10, 11, 13, 16, 18]
length = len(NumList)

mid = 0
low = 0
high = length-1
result = -1

search = int(input("enter number to search    :"))

while low <= high :
    mid = (low+high) // 2
    if NumList[mid] == search:
        result = mid
        break
    elif search < NumList[mid]:
        high = mid-1
    else:
        low = mid+1

if result != -1:
    print(result+1)
else:
    print("not found")
