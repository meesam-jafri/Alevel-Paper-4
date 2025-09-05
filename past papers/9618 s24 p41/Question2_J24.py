class Tree:
    #PRIVATE TreeName : STRING
    #PRIVATE HeightGrowth : INTEGER
    #PRIVATE MaxHeight : INTEGER
    #PRIVATE MaxWidth : INTEGER
    #PRIVATE Evergreen : STRING
    def __init__(self, TreeNameP, HeightGrowthP, MaxHeightP, MaxWidthP, EvergreenP):
        self.__TreeName = TreeNameP
        self.__HeightGrowth = HeightGrowthP
        self.__MaxHeight = MaxHeightP
        self.__MaxWidth = MaxWidthP
        self.__Evergreen = EvergreenP
    
    def GetTreeName(self):
        return self.__TreeName
    def GetGrowth(self):
        return self.__HeightGrowth
    def GetMaxHeight(self):
        return self.__MaxHeight
    def GetMaxWidth(self):
        return self.__MaxWidth
    def Evergreen(self):
        return self.__Evergreen
    
def ReadData():
    TreeData = []
    try:
        file = open('Trees.txt', 'r')
        for index in range(9):
            record = file.readline().strip()
            name,Hgrowth,MHeight,Mwidth,evergreen = record.split(',')
            TreeData.append(Tree(name,int(Hgrowth),int(MHeight),int(Mwidth),evergreen))
        file.close()
        return TreeData
    except IOError:
        print("FILE NOT FOUND")

def PrintTrees(TreeP):
    evergreen = TreeP.Evergreen()
    if evergreen == "Yes":
        print(TreeP.GetTreeName(),"has a maximum height", TreeP.GetMaxHeight(), "a maximum width", TreeP.GetMaxWidth(), "and grows", TreeP.GetGrowth(), "cm a year. It does not lose its leaves.")
    else:
        print(TreeP.GetTreeName(),"has a maximum height", TreeP.GetMaxHeight(), "a maximum width", TreeP.GetMaxWidth(), "and grows", TreeP.GetGrowth(), "cm a year. It does lose its leaves.")

result = ReadData()
PrintTrees(result[0])

def ChooseTrees(treeP):
    global NewTrees

    maxH = int(input("enter max height : "))
    maxW = int(input('enter max width: '))
    evergreen = input('Tree should be evergreen? (Yes/No) : ')

    NewTrees = []
    for tree in treeP:
        if tree.GetMaxHeight() < maxH and tree.GetMaxWidth() < maxW and tree.Evergreen() == evergreen:
            NewTrees.append(tree)
            PrintTrees(tree)
    if len(NewTrees) == 0:
        print("No tree matched your requirement")
    else:
        buyname = input("enter the name of tree you would like to buy   :")
        buyheight = int(input('enter the height of tree you want to buy   :'))
        for Temp in NewTrees:
            name = Temp.GetTreeName()
            if name == buyname:
                TreeBought = Temp

                years = (TreeBought.GetMaxHeight() - buyheight )/ TreeBought.GetGrowth()
                print("it will take", years, "to grow to full height")
                break
ChooseTrees(result)



        
