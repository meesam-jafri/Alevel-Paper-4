NameList = []

limit = int(input("Enter number of names you want to store"))

#collectig data
for i in range(limit):
    name = input(f"Enter name {i+1}   :")
    NameList.append(name)

for i in range(limit-1):
    for item in range(limit -1 -i):
        if NameList[item] < NameList[item +1]:

            #swapping
            temp = NameList[item]
            NameList[item] = NameList[item +1]
            NameList[item +1] = temp


#output
print("\n*** All the names are sorted in alphabetical order ***")
for name in NameList:
    print (name)

