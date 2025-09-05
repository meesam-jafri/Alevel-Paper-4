class Balloon:
    #PRIVATE Health : INTEGER
    #PRIVATE Colour : STRING
    #PRIVATE DefenceItem : STRING
    def __init__(self,ColourP, DefenceItemP):
        self.__Health = 100
        self.__Colour = ColourP
        self.__DefenceItem = DefenceItemP
    def GetDefenceItem(self):
        return self.__DefenceItem
    
    def ChangeHealth(self, Number):
        self.__Health = self.__Health + Number

    def CheckHealth(self):
        if self.__Health <= 0:
            return True
        else:
            return False
        
defenceitem = input("enter a Defense Item : ")
colour = input('enter a colour : ')
Balloon1 = Balloon(colour,defenceitem)

def Defend(balloon):

    OpponentStrength = int(input('enter strength of balloon : '))
    balloon.ChangeHealth(-OpponentStrength)
    defence = balloon.GetDefenceItem()
    print(defence)
    healthcheckresult = balloon.CheckHealth()
    if healthcheckresult == True:
        print("No health remaining")
    else:
        print("Health remaining")

Defend(Balloon1)