#DECLARE ArrayData : Array[0:19, 0:9] of INTEGER
import random
ArrayData = [[0]*10 for x in range(10)]

for count in range(10):
    for item in range(10):
        x = random.randint(1,100)
        ArrayData[count][item] = x

def printarr():
    global ArrayData
    string = ""
    for x in range(10):
        for y in range(10):
            string = string +" " + str(ArrayData[x][y])
        print(string)
        string = ""

def BinarySearch(searcharray, lower, upper,searchvalue):
    if upper >= lower:
        Mid = (lower+upper) // 2
        if searcharray[0][Mid] == searchvalue:  
            return Mid
        elif searcharray[0][Mid] > searchvalue:
            return BinarySearch(searcharray, lower, Mid-1, searchvalue)
        else:
            return BinarySearch(searcharray,Mid+1, upper, searchvalue)
    return -1

print("BEFORE:")
printarr()
Arraylength = 10
for x in range(Arraylength):
    for y in range(Arraylength -1):
        for z in range(Arraylength- y -1):
            if ArrayData [x][z] > ArrayData[x][z+1]:
                tempvalue = ArrayData[x][z]
                ArrayData[x][z] = ArrayData[x][z+1]
                ArrayData[x][z+1] = tempvalue
            
print("AFTER:")
printarr()


firstcheck = int(input('enter a number  '))
secondcheck = int(input('enther a number'))
print(BinarySearch(ArrayData, 0,9,firstcheck))
print(BinarySearch(ArrayData, 0,9,secondcheck))

