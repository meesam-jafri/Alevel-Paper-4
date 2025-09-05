contacts = []*2
limit = int(input("Enter the NUMBER of names and phone number you will store      :"))

#collecting data
for row in range(limit):
    name = input(f"Enter name {row+1}             :")
    PhoneNum = input(f"Enter phone number of {name}:")
    contacts.append([name, PhoneNum])

for i in range(limit-1):
    for item in range(limit -1 -i):
        if contacts[item][0] > contacts[item +1][0]:

            #swapping names
            temp = contacts[item][0]
            contacts[item][0] = contacts[item +1][0]
            contacts[item +1][0] = temp

            #swapping phone numbers
            temp = contacts[item][1]
            contacts[item][1] = contacts[item +1][1]
            contacts[item +1][1] = temp

#ouptut
print("\n*** All the names and phone numbers are sorted in alphabetical order ***")
for c in contacts:
    print(c)