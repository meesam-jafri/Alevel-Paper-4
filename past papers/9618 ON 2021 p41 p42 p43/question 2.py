class Picture:
    #PRIVATE Description : STRING
    #PRIVATE Width : INTEGER
    #PRIVATE Height : INTEGER
    #PRIVATE FrameColour : STRING
    def __init__(self,DescP, WidthP, HeightP, FrameColourP):
        self.__Description = DescP
        self.__Width = WidthP
        self.__Height = HeightP
        self.__FrameColour = FrameColourP

    def GetDescription(self):
        return self.__Description
    def GetHeight(self):
        return self.__Height
    def GetWidth(self):
        return self.__Width
    def GetColour(self):
        return self.__FrameColour
    def SetDescription(self, newdesc):
        self.__Description = newdesc

#DECLARE PictureArray : ARRAY[0:99] OF Picture
PictureArray = [] #100

def ReadData():
    global PictureArray
    try:
        file = open('Pictures.txt','r')
        data = file.readline().strip()
        count = 0
        while data != "":
            description = data
            width = int(file.readline().strip())
            height = int(file.readline().strip())
            framecolour = file.readline().strip()
            PictureArray.append(Picture(description,width, height,framecolour))
            count +=1
            data = file.readline().strip()
        file.close()
        return count
        
    except IOError:
        print('FILE NOT FOUND')

x =ReadData()
print(PictureArray)

Framecolour=input('Enter colour: ')
Framecolour = Framecolour.lower
maxWidth = int(input('Enter width: '))
maxheight = int(input('Enter Height: '))

found = False
for pic in range(x):
    if Framecolour == PictureArray[pic].GetColour():
        if maxheight <= PictureArray[pic].GetHeight():
            if maxWidth<= PictureArray[pic].GetWidth():
                print(PictureArray[pic].GetDescription() , str(PictureArray[pic].GetWidth()), str(PictureArray[pic].GetHeight()))

for Z in range(0, ReadData()): 
     
    if PictureArray[Z].GetColour() == Framecolour: 
         
        if(PictureArray[Z].GetWidth() <= maxWidth):           
            if (PictureArray[Z].GetHeight() <= maxheight): 
             print(PictureArray[Z].GetDescription(), " " , 
str(PictureArray[Z].GetWidth()), " ", 
str(PictureArray[Z].GetHeight())) 