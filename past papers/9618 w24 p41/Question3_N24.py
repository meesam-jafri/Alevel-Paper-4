'''Initialisation'''
#DECLARE LinkedList : ARRAY[0:19,0:1] of INTEGER
LinkedList = []
FirstEmpty = 0
FirstNode = -1
for index in range(20):
    LinkedList.append([-1,index+1])
LinkedList[19][1] = -1

'''Inserting Data'''

#IN this part do what the question is saying, dont apply own logic of notes
def InsertData(): 
    global LinkedList 
    global FirstNode 
    global FirstEmpty 
    for count  in range(5):
        if FirstEmpty != -1:
            freepointer = LinkedList[FirstEmpty][1]
            number = int(input('enter a number :'))
            LinkedList[FirstEmpty][0] = number
            LinkedList[FirstEmpty][1] = FirstNode
            FirstNode = FirstEmpty
            FirstEmpty = freepointer

'''Output'''
def OutputLinkedList():
    global LinkedList 
    global FirstNode 
    global FirstEmpty 

    currentpointer = FirstNode
    while currentpointer != -1 :   
        print(LinkedList[currentpointer][0])
        currentpointer = LinkedList[currentpointer][1]

InsertData()
OutputLinkedList()


'''DELETION of NODE'''

#In this first search for the index where data is and store it in currentpointer
#store the idex of previous data from the current pointer in previouspointer
# after getting both pointers check if the data is at the first place(pointed by firstnode)
#if yes then just change the first node pointer to currentpointer's next pointer
#if no then data must be in between the list
#the currentpointer's next pointer is stored in the previouspointer's next pointer
#now the node has no connection with the linked list just store it in empty list
#FirstEmpty is stored in deletednode's nextpointer
#First empty will be equal to current pointer
def RemoveData(DataToRemove):
    global LinkedList 
    global FirstNode 
    global FirstEmpty 

    currentpointer = FirstNode
    while currentpointer != -1 and LinkedList[currentpointer][0] != DataToRemove:
        previouspointer = currentpointer
        currentpointer = LinkedList[currentpointer][1]

    if currentpointer == FirstNode:
        FirstNode = LinkedList[currentpointer][1]
    else:        
        LinkedList[previouspointer][1] = LinkedList[currentpointer][1]
    
    LinkedList[currentpointer][1] = FirstEmpty
    LinkedList[currentpointer][0] = -1
    FirstEmpty = currentpointer
RemoveData(5)
print('AFTER')
OutputLinkedList()