class Card:
    #PRIVATE Number :INTEGER
    #PRIVATE Colour : STRING

    def __init__(self, NumberP, ColourP):
        self.__Number = NumberP
        self.__Colour = ColourP

    def GetNumber(self):
        return self.__Number
    def GetColour(self):
        return self.__Colour
    
Card1 = Card(1, "red")
Card2 = Card(2 ,"red")
Card3 = Card(3, "red")
Card4 = Card(4, 'red')
Card5 = Card(5, "red")
Card6 = Card(1, 'blue')
Card7 = Card(2, 'blue')
Card8 = Card(3, "blue")
Card9 = Card(4, 'blue')
Card10= Card(5, 'blue')
Card11= Card(1,'yellow')
Card12= Card(2,'yellow')
Card13= Card(3,'yellow')
Card14= Card(4,'yellow')
Card15= Card(5,'yellow')

class Hand:
    #PRIVATE Cards : ARRAY[0:9] OF Card
    #PRIVATE FirstCard : INTEGER
    #PRIVATE NumberCards : INTEGER
    
    def __init__(self,cardoneP, cardtwoP, cardthreeP, cardfourP, cardfiveP):
        self.__Cards = []
        self.__Cards.append(cardoneP)
        self.__Cards.append(cardtwoP)
        self.__Cards.append(cardthreeP)
        self.__Cards.append(cardfourP)
        self.__Cards.append(cardfiveP)
        self.__FirstCard = 0
        self.__NumberCards = 5
        
    def GetCard(self, indexP):
        return self.__Cards[indexP]
    
Player1 = Hand(Card1, Card2, Card3, Card4, Card11)
Player2 = Hand(Card12, Card13, Card14, Card15,Card6)

def CalculateValue(Playerhand):
    total = 0
    for cardnum in range(5):
        x = Playerhand.GetCard(cardnum)
        y = x.GetNumber()
        if x.GetColour() == 'red':
            total = total + 5 + y
        elif x.GetColour() == 'blue':
            total = total + 10 + y
        else:
            total = total + 15 + y
    return total

score1 = CalculateValue(Player1)
score2 = CalculateValue(Player2)
if score1 > score2:
    print("PLayer 1 is the winner")
elif score1 < score2:
    print("PLayer 2 is the winner")
else:
    print("DRAW")
