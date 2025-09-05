# DECLARE PlayerData : ARRAY[0:11, 0:2] AS STRING
global PlayerData
PlayerData = []*11

def ReadHighScores():
    global PlayerData

    try:
        file = open('HighScore.txt', 'r')
        for i in range(10):
            name = file.readline().strip()
            score = int(file.readline().strip())
            PlayerData.append([name,score])
        file.close
        PlayerData.append(["",0])
    except:
        print("file not found")
    

def OutputHighScores():
    global PlayerData
    for count in range(10):
        name = PlayerData[count][0]
        score = PlayerData[count][1]
        print(name,score)

ReadHighScores()

NewName = ""
while len(NewName) != 3:
    NewName = input('Enter a 3-character player name: ')
NewScore = -1
while NewScore< 1 or NewScore>100000:
    NewScore = int(input('Enter a score in range 1 to 100000:  '))



def NewListMaker(newname,newscore):
    global PlayerData

    PlayerData[10][0] = newname
    PlayerData[10][1] = newscore
    holdpointer = 10
    hold = PlayerData[holdpointer][1]
    currentpointer = holdpointer +1

    while currentpointer != 11 and PlayerData[currentpointer][1] > hold:

        temp1 = PlayerData[currentpointer][1]
        PlayerData[currentpointer] = PlayerData[currentpointer+1][1]
        temp2 = PlayerData[currentpointer][0]
        PlayerData[currentpointer] = PlayerData[currentpointer+1][0]
        currentpointer = currentpointer +1
    PlayerData[currentpointer][1] = temp1


def DescendingSort(newN,newS):
    PlayerData[10][0] = newN
    PlayerData[10][1] = newS
    for x in range(len(PlayerData)):
        for y in range(len(PlayerData) -1):
            if PlayerData[y][1] < PlayerData[y+1][1]:
                temp = PlayerData[y+1][1]
                PlayerData[y+1][1] = PlayerData[y][1]
                PlayerData[y][1]=temp 
                temp = PlayerData[y+1][0]
                PlayerData[y+1][0] = PlayerData[y][0]
                PlayerData[y][0]=temp

print("Before :")
OutputHighScores()

DescendingSort(NewName,NewScore)

print("After:")
OutputHighScores()








#OutputHighScores()
#NewListMaker()
#OutputHighScores()







def WriteTopTen():
    global PlayerData
    try:
        file2 = open('NewHighScore.txt', "w")
        for count in range(10):
            name = PlayerData[count][0]
            file2.writelines(name)
            score = str(PlayerData[count][1])
            file2.writelines(score)
        file2.close
    except:
        print("File not found")

#WriteTopTen()




