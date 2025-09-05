#DECLARE arrayData : ARRAY[0:9] OF INTEGER
arrayData = [10,5,6,7,1,12,13,15,21,8]

def linearSearch(search):
    for index in range(10):
        if int(search) == arrayData[index]:
            return True
    return False
search = int(input('enter an integer'))
x = linearSearch(search)
if x == False:
    print("data not found")
else:
    print('data found')

def bubbleSort():
    #DECLARE TEMP : INTEGER
    global arrayData

    for x in range(len(arrayData)):
        for y in range(len(arrayData)-1-x):
            if arrayData[y]>arrayData[y+1]:
                temp = arrayData[y]
                arrayData[y] = arrayData[y+1]
                arrayData[y+1] = temp
bubbleSort()
print (arrayData)
