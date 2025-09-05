class Card:
        #PRIVATE Number :INTEGER
        #PRIVATE Colour :STRING
    def __init__(self, NumberP, ColourP):

        self.Number = NumberP
        self.Colour = ColourP

    def GetNumber(self):
        return self.Number
    def GetColour(self):
        return self.Colour
    
#DECLARE CardArray : ARRAY[0:30] AS Card
CardArray = [0]*30
file = open('CardValues.txt', 'r')
for item in range(30):
    x = int(file.readline().strip())
    y= file.readline().strip()
    CardArray[item] = Card(x,y)
file.close()



unavailable = [False]*30
def ChooseCard():
    global unavailable
    FLAG = True
    while FLAG == True:
        cardselected = int(input("select a card between 1 to 30"))
        if cardselected < 1 or cardselected > 30:
            print("number must be between 1 to 30")
        elif unavailable[cardselected-1] == True:
            print('Already taken')
        else:
            print('valid')
            FLAG= False
    unavailable[cardselected-1] = True
    return cardselected-1

player1 = []
for cardnum in range(4):
    x = ChooseCard()
    player1.append(CardArray[x])

for k in range(4):
    print(player1[k].GetNumber())
    print(player1[k].GetColour())



        