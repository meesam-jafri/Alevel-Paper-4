#Q1 (a)
data = [[""]*2 for i in range(11)] #string

#(b)
def ReadHighScores():
    File = open("HighScore.txt", 'r') 
    for x in range(0, 10): 
        data[x][0] = File.readline()
        data[x][1] = File.readline()
    File.close

ReadHighScores()

#(c)
def OutputHighScores():
    for y in range(0, 11):
        output = data[y][0] + data[y][1]
        print(output)

OutputHighScores()


name = input("give players name: ")
score = int(input("give score:  "))
while len(name) != 3:
    name = input ("enter 3 letter name")
while score > 100000 or score < 1:
    score = input("enter score in range 0 to 100000")

def newtopten(name, score):
    if score > data[10][1]:
