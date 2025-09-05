#DECLARE DataStored : ARRAY[0:19] OF INTEGER
#DECLARE NumberItems : INTEGER
global DataStored
global NumberItems
DataStored = [0]*20
NumberItems = 0

def Initialise():
    global DataStored
    global NumberItems
    flag = False
    while flag == False:    
        quantity = int(input("Enter total numbers u want to store :"))
        if quantity > 0 and quantity<21:
            flag = True
    for index in range(quantity):
        num = int(input("enter a number:  "))
        DataStored[index]= num
    NumberItems = quantity




def BubbleSort():
    global DataStored
    global NumberItems

    for x in range(NumberItems):
        for y in range(NumberItems -1):
            if DataStored[y] > DataStored[y+1]:
                temp = DataStored[y]
                DataStored[y] = DataStored[y+1]
                DataStored[y+1] = temp




def BinarySearch(DataToFind):
    global DataStored
    global NumberItems

    high = NumberItems
    low = 0
    mid = -1

    while low<= high:
        mid = (high+low) //  2
        if DataStored[mid] == DataToFind:
            return mid
        elif DataStored[mid] > DataToFind:
            high = mid -1
        else:
            low = mid +1
    return -1


NumberItems = 0
Initialise()
BubbleSort()
for count in range(NumberItems):
    print(DataStored[count])
    
search = int(input('enter a number to search : '))
print(BinarySearch(search))
