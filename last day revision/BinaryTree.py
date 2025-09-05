# There are 3 things in Binary tree
#Adding Node, searching node, output nodes(Inorder, Postorder, Preorder)

#Initializing Tree
class Root:
    def __init__(self, leftpointerP,datap, rightpointerp):
        self.Data = datap
        self.LeftPointer = leftpointerP
        self.RightPointer = rightpointerp

BinaryTree = [Root(1, 50, 2), Root(3, 30, 4), Root(-1, 70, 5), Root(-1, 20, -1), Root(-1, 40, -1), Root(-1, 80, -1), Root(-1, -1, -1), Root(-1, -1, -1), Root(-1, -1, -1)]
RootPointer = 0    # Root node is at index 0 (data = 50)
FreeNode = 6       # First available free node is at index 6

def AddNode():
    global BinaryTree
    global RootPointer
    global FreeNode

    if FreeNode >9:
        print('Tree is full')
    else:
        newdata = int(input('Enter data to store :'))
        
        BinaryTree[FreeNode] = Root(-1,newdata,-1)

        currentpointer = RootPointer
        placed = False
        while placed == False:
            if BinaryTree[currentpointer].Data > newdata:
                if BinaryTree[currentpointer].LeftPointer == -1:
                    BinaryTree[currentpointer].LeftPointer = FreeNode
                    placed = True
                else:
                    currentpointer = BinaryTree[currentpointer].LeftPointer
                
            else:
                if BinaryTree[currentpointer].RightPointer == -1:
                    BinaryTree[currentpointer].RightPointer = FreeNode
                    placed = True
                else:
                    currentpointer = BinaryTree[currentpointer].RightPointer
        FreeNode = FreeNode +1


def OutputInorder(Root):
    global BinaryTree
    global FreeNode

    if BinaryTree[Root].LeftPointer != -1:
        OutputInorder(BinaryTree[Root].LeftPointer)
    print(BinaryTree[Root].Data)
    if BinaryTree[Root].RightPointer != -1:
        OutputInorder(BinaryTree[Root].RightPointer)

def SearchData():
    global BinaryTree
    global RootPointer
    global FreeNode

    search  = int(input("enter data to search"))
    currentpointer = RootPointer
    while currentpointer != -1 and BinaryTree[currentpointer].Data != search:
        
        if BinaryTree[currentpointer].Data > search:
            currentpointer = BinaryTree[currentpointer].LeftPointer
        else:
            currentpointer = BinaryTree[currentpointer].RightPointer

    print(currentpointer)


SearchData()
OutputInorder(RootPointer)
AddNode()
OutputInorder(RootPointer)
AddNode()
OutputInorder(RootPointer)