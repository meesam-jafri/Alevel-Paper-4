#DECLARE DataArray : ARRAY[0:99] OF INTEGER
DataArray = []

def ReadFile():
    global DataArray
    try:
        file = open("IntegerData.txt",'r')
        for index in range(100):
            data = int(file.readline().strip())
            DataArray.append(data)
        file.close()
    except IOError:
        print("File Not Found")

def FindValues():
    num = int(input("Enter a number between 1 and 100 inclusive:  "))
    if num > 100 or num < 1:
        FindValues()
    else:
        count = 0
        for index in range(100):
            if DataArray[index] == str(num):
                count = count +1
        return count
    
ReadFile()
result = FindValues()
print("Number of times the number appears in the array : ", result)

def BubbleSort():
    global DataArray

    for x in range(100):
        for y in range(99):
            if DataArray[y] > DataArray[y+1]:
                temp = DataArray[y]
                DataArray[y] = DataArray[y+1]
                DataArray[y+1] = temp

BubbleSort()
for data in DataArray:
    print(data)