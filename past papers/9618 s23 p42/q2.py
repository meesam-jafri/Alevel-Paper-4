class SaleData():
    def __init__(self, IDp , QuantityP):
        self.ID= IDp
        self.Quantity = QuantityP


#DECLARE CircularQueue : Array[0:4] OF SaleData
#DECLARE Head : INTEGER
#DECLARE Tail :INTEGER
#DECLARE NumerofItems : INTEGER
CircularQueue = [SaleData("", -1),SaleData("", -1),SaleData("", -1),SaleData("", -1),SaleData("", -1)]
global Head
global Tail
Head= 0
Tail =0
NumberofItems = 0

def Enqueue(newrec):
    global CircularQueue
    global Tail
    global NumberofItems

    if NumberofItems != 5:
        CircularQueue[Tail] = newrec
        Tail = Tail +1
        NumberofItems = NumberofItems +1
        if Tail == 5:
            Tail=0
        return 1
    else:
        return -1

def Dequeue():
    global CircularQueue
    global Head
    global NumberofItems
    if NumberofItems == 0:
        result = None
    else:
        result = CircularQueue[Head]
        Head = Head+1
        NumberofItems = NumberofItems - 1
        if Head == 5:
            Head = 0
    return result

def EnterRecords():

    recordid = input("Enter ID :")
    recordquantity = int(input("Enter Quantity :"))
    record = SaleData(recordid,recordquantity)
    Answer = Enqueue(record)
    if Answer == -1:
        print ("Full")
    else:
        print("Stored")

for count in range(6):
    EnterRecords()
value = Dequeue()
if value == None:
    print('Circular Queue is empty')
else:
    print('ID number is', value.ID )
    print('Quantity is', str(value.Quantity))
Enqueue(SaleData("LLP", 3))

for count in range(5):
    print("")
    print("ID:", CircularQueue[count].ID)
    print("Qunatiy", int(CircularQueue[count].Quantity))


