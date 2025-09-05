class EventItem():
    #PRIVATE EventName : STRING
    #PRIVATE Type : STRING
    #PRIVATE Difficulty : INTEGER

    def __init__(self, EventNameP, TypeP, DifficultyP):
        self.__EventName = EventNameP
        self.__Type = TypeP
        self.__Difficulty = DifficultyP

    def GetName(self):
        return self.__EventName
    def GetDifficulty(self):
        return self.__Difficulty
    def GetEventType(self):
        return self.__Type

#DECLARE Group : Array[0:4] OF EventItem    
Group = []  #5 items

Event1 = EventItem("Bridge", "jump", 3)
Event2 = EventItem("Water Wade", "swim", 4)
Event3 = EventItem("100 mile run", 'run', 5)
Event4 = EventItem('Gridlock', 'drive', 2)
Event5 = EventItem('Wall on wall', 'jump',4)
Group.append(Event1)
Group.append(Event2)
Group.append(Event3)
Group.append(Event4)
Group.append(Event5)

class Character():
    #PRIVATE CharacterName : STRING
    #PRIVATE Jump : INTEGER
    #PRIVATE Swim : INTEGER
    #PRIVATE Run : INTEGER
    #PRIVATE Drive : INTEGER

    def __init__(self,CharNameP, JumpP, SwimP, RunP, DriveP):
        self.__CharacterName = CharNameP
        self.__Jump = JumpP
        self.__Swim = SwimP
        self.__Run = RunP
        self.__Drive = DriveP

    def CalculateScore(self, EventType, difficulty):
        
        if EventType == 'jump':
            eventskill = self.__Jump
        elif EventType == 'swim':
            eventskill = self.__Swim
        elif EventType == 'run':
            eventskill = self.__Run
        elif EventType == 'drive':
            eventskill = self.__Drive
        
        if eventskill >= difficulty:
            percentage = 100
        else:
            subtract = difficulty - eventskill
            if subtract == 1:
                percentage = 80
            elif subtract == 2:
                percentage = 60
            elif subtract == 3:
                percentage = 40
            else:
                percentage = 20

        return percentage


#DECLARE char1 : Character
#DECLARE char2 : Character

char1 = Character("Tarz", 5,3,5,1)
char2 = Character("Geni", 2,2,3,4)

TotalScore_Char1 = 0
TotalScore_Char2 = 0

for event in Group:
    char1Score = char1.CalculateScore(event.GetEventType() , event.GetDifficulty())
    char2Score = char2.CalculateScore(event.GetEventType() , event.GetDifficulty())
    if char1Score > char2Score:
        print("Tarz Won the event", event.GetName())
    elif char1Score < char2Score:
        print("Geni Won the event", event.GetName())        
    else:
        print("Event is DRAW")
    TotalScore_Char1 = char1Score + TotalScore_Char1
    TotalScore_Char2 = char2Score + TotalScore_Char2

if TotalScore_Char1 > TotalScore_Char2:
    print("Tarz has the most points in group")
elif TotalScore_Char1 < TotalScore_Char2:
    print("Geni has the most points in group")
else:
    print("It is a draw between both players in the Group")

