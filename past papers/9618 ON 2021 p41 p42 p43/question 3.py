#DECLARE ArrayNodes : ARRAY[0:19] OF INTEGER
#DECLARE RootPointer : INTEGER
#DECLARE Freeode : INTEGER
ArrayNodes = [[-1,-1,-1] for i in range(20)]
RootPointer = -1
FreeNode = 0

def Addnode():
    global ArrayNodes
    global RootPointer
    global FreeNode

    NodeData = int(input('Enter the data'))
    if FreeNode <=19 :
        ArrayNodes[FreeNode][0] = -1
        ArrayNodes[FreeNode][1] = NodeData
        ArrayNodes[FreeNode][2] = -1

        if RootPointer == -1:
            RootPointer = 0
        else:
            placed = False
            CurrentNode = RootPointer
            while placed == False:
                if NodeData < ArrayNodes[CurrentNode][1]:
                    if ArrayNodes[CurrentNode][0] == -1:
                        ArrayNodes[CurrentNode][0] = FreeNode
                        placed = True
                    else:
                        CurrentNode = ArrayNodes[CurrentNode][0]
                else:
                    if ArrayNodes[CurrentNode][2] == -1:
                        ArrayNodes[CurrentNode][2] = FreeNode
                        placed = True
                    else:
                        CurrentNode = ArrayNodes[CurrentNode][2]
        FreeNode = FreeNode +1     
    else:
        print('Tree is full')

def PrintAll():
    global ArrayNodes

    for count in range(FreeNode):
        print(ArrayNodes[count][0],"     ",ArrayNodes[count][1],"     ",ArrayNodes[count][2])


for i in range(10):
    Addnode()
PrintAll()

def InOrder(root):
    if ArrayNodes[root][0] != -1:
        InOrder(ArrayNodes[root][0])
    print(ArrayNodes[root][1])
    if ArrayNodes[root][2] != -1:
        InOrder(ArrayNodes[root][2])

(InOrder(RootPointer))
        