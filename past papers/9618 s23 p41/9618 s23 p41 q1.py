#  9618_s23_qp_41 Q1

#(a)(i)

# DECLARE DataArray : Array[0:25] as INTEGER
DataArray = []

#(ii)
try:
    file = open("Data.txt", "r")
    for x in range(25):
        filedata = int(file.readline().strip())
        DataArray.append(filedata)

    file.close()
except IOError:
    print("DATA NOT FOUND")


#(b)
def PrintArray(arr):
    text = str(arr[0])
    for y in range(1,25):
        text = text + " " + str(arr[y])
    print(text)

PrintArray(DataArray)

#(c)
def LinearSearch(arr, search):
    total = 0
    for i in range(25):
        if search == arr[i]:
            total = total+1
    return total

#(d)
flag = False
while flag == False:
    search = int(input("a whole number between 0 and 100"))
    if search >= 0 and search <= 100:
        count = LinearSearch(DataArray,search)
        print(f"The number {search} is found {count} times.")
        flag = True