#there are 5 types of questions in linked list
#1 add node in unordered linkedlist
#2 delete node
#3 search node
#4 ouput node
#5 add node in ordered linkedlist

#Initializing linked list using class
class node:
    def __init__(self, dataP, nextnodeP):
        self.Data = dataP
        self.NextNode = nextnodeP
linkedList = [node(1,1),node(5,4),node(6,7),node(7,-1),node(2,2),node(0,6),node(0,8),node(56,3),node(0,9),node(0,-1)]
#startPointer = 0
#emptyList=5

def addnode():
    global linkedList
    global startPointer
    global emptyList

    if emptyList == -1:
        print("No space")
    else:
        DataToAdd = int(input('Enter number to add :'))
        nextempty = linkedList[emptyList].NextNode
        linkedList[emptyList].Data = DataToAdd
        linkedList[emptyList].NextNode = -1


        currentpointer = startPointer
        previouspointer = 0
        while currentpointer != -1:
            previouspointer = currentpointer
            currentpointer = linkedList[currentpointer].NextNode
        if currentpointer == startPointer:
            startPointer = emptyList
        else:
            linkedList[previouspointer].NextNode = emptyList
            
        emptyList = nextempty
        print('data added')
def outputLinkedList():
    global linkedList
    global startPointer
    global emptyList
    currentpointer = startPointer
    while currentpointer != -1:
        print(linkedList[currentpointer].Data)
        currentpointer = linkedList[currentpointer].NextNode


def deletenode(datatoremove):
    global linkedList
    global startPointer
    global emptyList

    if startPointer == -1: #checking if list is empty
        print('linkedlist is empty')
    else:
        currentpointer = startPointer
        previouspointer = 0
        while currentpointer != -1 and linkedList[currentpointer].Data != datatoremove: #finding node to be removed
            previouspointer = currentpointer
            currentpointer = linkedList[currentpointer].NextNode
        
        if currentpointer != -1: #if found in Linkedlist
            if currentpointer == startPointer: #if found in the first value
                startPointer = linkedList[startPointer].NextNode
            else: #if found in between the nodes or in last
                linkedList[previouspointer].NextNode = linkedList[currentpointer].NextNode
            
            #adding removed node to empty list
            linkedList[currentpointer].Data = -1
            linkedList[currentpointer].NextNode = emptyList
            emptyList = currentpointer
            deletenode(datatoremove)     #RECURSION TO REMOVE ALL THE DATA WHICH OCCURED AS datatoremove
        else:
            print('data to be removed not found')


"""Ordered linkedlist"""
#every code will be the same except addnode as now we have to insert in the order and specific place

OrderedList = [
    node(10, 3),   # Index 0: Start of active list → 10
    node(-1, 2),   # Index 1: Free
    node(-1, 5),   # Index 2: Free
    node(25, 4),   # Index 3: → 25
    node(30, -1),  # Index 4: → 30 → End of list
    node(-1, 6),   # Index 5: Free
    node(-1, 7),   # Index 6: Free
    node(-1, 8),   # Index 7: Free
    node(-1, 9),  # Index 8: Free
    node(-1, -1)   # Index 9: Free
]


STARTPOINTEr = 0
EMPTYPOINTEr = 1
def orderedaddnode():
    global OrderedList
    global STARTPOINTEr
    global EMPTYPOINTEr

    if EMPTYPOINTEr != -1:
        datatoadd = int(input("enter data to add"))
        nextfree = OrderedList[EMPTYPOINTEr].NextNode
        OrderedList[EMPTYPOINTEr].Data = datatoadd

        currentpointer = STARTPOINTEr 
        previouspointer = 0
        while currentpointer != -1 and OrderedList[currentpointer].Data < datatoadd:
            previouspointer  = currentpointer
            currentpointer = OrderedList[currentpointer].NextNode
        if currentpointer == STARTPOINTEr:
            STARTPOINTEr = EMPTYPOINTEr
            OrderedList[EMPTYPOINTEr].NextNode = currentpointer
        else:
            OrderedList[previouspointer].NextNode = EMPTYPOINTEr
            OrderedList[EMPTYPOINTEr].NextNode = currentpointer

        EMPTYPOINTEr = nextfree

        
    else:
        print("no space in linked list")

def OutputOrderedList():
    global OrderedList
    global STARTPOINTEr
    global EMPTYPOINTEr
    currentpointer = STARTPOINTEr
    while currentpointer != -1:
        print(OrderedList[currentpointer].Data)
        currentpointer = OrderedList[currentpointer].NextNode
    

orderedaddnode()    
OutputOrderedList()