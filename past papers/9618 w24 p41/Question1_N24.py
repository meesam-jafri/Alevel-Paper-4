def ReadData():

    ItemArray = [] #String
    try:
        file=open('Data.txt', 'r')
        for count in range(45):
            ItemArray.append(file.readline().strip())
        file.close()
        return ItemArray
    except IOError:
        print("File Not Found")

def FormatArray(arrayP):

    string = arrayP[0]
    for index in range(1,45):
        string = string +" "+ arrayP[index]
    return string


def CompareStrings(string1 , string2):
    equal = False
    if string1 > string2:
        return 1
    else:
        return 2
                
def Bubble(array):
    for x in range(len(array)):
        for y in range(len(array) -1):
            if CompareStrings(array[y],array[y+1]) == 1:
                temp = array[y+1]
                array[y+1] = array[y]
                array[y] = temp

    return array

array = ReadData()
x = Bubble(array)
print(FormatArray(x))