class Horse:
    #PRIVATE Name : STRING
    #PRIVATE MaxFenceHeight : INTEGER
    #PRIVATE PercentageSuccess : INTEGER
    def __init__(self,NameP, MaxFenceHeightP, PercentageP):
        self.__Name = NameP
        self.__MaxFenceHeight = MaxFenceHeightP
        self.__PercentageSuccess = PercentageP

    def GetName(self):
        return self.__Name
    def GetMaxFenceHeight(self):
        return self.__MaxFenceHeight
    
    def Success(self,height,risk):
        if height > self.__MaxFenceHeight:
            percent = self.__PercentageSuccess * 0.2
        else:
            if risk == 1:
                percent = self.__PercentageSuccess * 1
            elif risk == 2:
                percent = percent = self.__PercentageSuccess * 0.9
            elif risk == 3:
                percent = self.__PercentageSuccess * 0.8
            elif risk == 4:
                percent = self.__PercentageSuccess * 0.7
            else:
                percent = self.__PercentageSuccess * 0.6
        return percent

class Fence:
    #PRIVATE Height : INTEGER
    #PRIVATE Risk : INTEGER
    def __init__(self,Heightp,RiskP):
        self.__Height = Heightp
        self.__Risk = RiskP
    def GetHeight(self):
        return self.__Height
    def GetRisk(self):
        return self.__Risk

#DECLARE Horses : Array[0:1] OF Horse
Horses = []
Horses.append(Horse("Beauty",150,72))
Horses.append(Horse("Jet",160,65))
print(Horses[0].GetName())
print(Horses[1].GetName())

#DECLARE Course : Array[0:3] OF Fence
Course = []
valid = False
for count in range(4):
    while valid == False:
        height = int(input('Enter height between 70-180cm   :'))
        if height >=70 and height <=180:
            valid = True

    valid = False
    while valid == False:    
        risk = int(input("Enter risk between 1 to 5   :"))
        if risk >=1 and risk<= 5:
            valid = True

    valid = False
    Course.append(Fence(height,risk))

for horse in Horses:
    for index in range(4):
        print("The horse", horse.GetName(), "at fence", (index+1),"has a", horse.Success(Course[index].GetHeight(),Course[index].GetRisk()), "%" ,"chance of success")

for count in range(2):
    total = 0
    for index in range(4):
        success = Horses[count].Success(Course[index].GetHeight(),Course[index].GetRisk())
        total = total + success
    avg = total/4
    if count == 0:
        horse1avg = avg
    else:
        horse2avg = avg
    print("The horse", Horses[count].GetName(),"has an average", avg,"%","chance of jumping over all four fences")
if horse1avg > horse2avg:
    print(Horses[0].GetName(), "has the highest average chance of success")
else:
    print(Horses[1].GetName(), "has the highest average chance of success")    