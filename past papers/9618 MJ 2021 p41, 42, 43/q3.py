class TreasureChest():
    def __init__(self, questionP, answerP, pointsP):
        #Private question : STRING
        #Private answer : INTEGER
        #Private points : INTEGER
        self.question = questionP  #STRING
        self.answer = answerP      #INTEGER
        self.points = pointsP      #INTEGER
    def getQuestion(self):
        return self.question
    def checkAnswer(self, AnswerP):
        if AnswerP == int(self.answer):
            return True
        else:
            return False
    def getPoints(self, AttemptsNo):
        if AttemptsNo == 1:
            return int(self.points)
        elif AttemptsNo == 2:
            return (int(self.points) // 2)
        elif AttemptsNo == 3 or AttemptsNo == 4:
            return (int(self.points)//4)
        else:
            return 0

arrayTreasure = []
def readData():
    global arrayTreasure
    try:
        file = open("C:\\Users\\TLS\Desktop\\python things\\A2 P4\\past papers\\9618 2021 p42\\TreasureChestData.txt", 'r')
        data = file.readline().strip()
        while data != "":
            question = data
            answer =  file.readline().strip()
            points =  file.readline().strip()
            arrayTreasure.append(TreasureChest(question,answer,points))
            data = file.readline().strip()
        file.close()
    except IOError:
        print('file not found')

readData()
ques = int(input('enter a number between 1 to 5  :'))
if ques > 0 and ques < 6:    
    result = False
    attempts = 0
    while result == False:
        answer = int(input(arrayTreasure[ques-1].getQuestion()))
        result = arrayTreasure[ques-1].checkAnswer(answer)
        attempts = attempts +1
    
    print("You are awarded", int(arrayTreasure[ques-1].getPoints(attempts)), "points")