#DECLARE Highcores : Array[0:1 , 0:6] OF STRING
HighScores = [["","",""],["","",""],["","",""],["","",""],["","",""],["","",""],["","",""]]

def ReadData():
    global HighScores
    try:
        file = open("HighScoreTable.txt",'r')
        for index in range(7):
            HighScores[index][0] = file.readline().strip()
            HighScores[index][1] = file.readline().strip()
            HighScores[index][2] = file.readline().strip()
        file.close()
        return HighScores
    except IOError:
        print('File Not Found')

def OutputHighScores(array):
    for index in range(7):
        print(array[index][0] , "reached level", array[index][1], "with a score of", array[index][2])

def SortScores():
    global HighScores

    for x in range(len(HighScores)):
        for y in range(len(HighScores) -1):
            if HighScores[y][1] < HighScores[y+1][1]:
                temp = HighScores[y+1][0]
                HighScores[y+1][0] = HighScores[y][0]
                HighScores[y][0] = temp
                
                temp = HighScores[y+1][1]
                HighScores[y+1][1] = HighScores[y][1]
                HighScores[y][1] = temp

                temp = HighScores[y+1][2]
                HighScores[y+1][2] = HighScores[y][2]
                HighScores[y][2] = temp
            elif int(HighScores[y][1]) == int(HighScores[y+1][1]):
                if int(HighScores[y][2]) < int(HighScores[y+1][2]):
                    temp = HighScores[y][0]
                    HighScores[y][0] = HighScores[y+1][0]
                    HighScores[y+1][0] = temp

                    temp = HighScores[y][1]
                    HighScores[y][1] = HighScores[y+1][1]
                    HighScores[y+1][1] = temp

                    temp = HighScores[y][2]
                    HighScores[y][2] = HighScores[y+1][2]
                    HighScores[y+1][2] = temp
    
    return HighScores




HighScores = ReadData()
print('Before')
OutputHighScores(HighScores)
HighScores = SortScores()
print('After')
OutputHighScores(HighScores)



