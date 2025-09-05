#DECLARE Animals : STRING
global Animals
Animals = [""]*10

Animals[0] = "horse"
Animals[1] = 'lion'
Animals[2] = 'rabbit'
Animals[3] = 'mouse'
Animals[4] = 'bird'
Animals[5] = 'deer'
Animals[6] = 'whale'
Animals[7] = 'elephant'
Animals[8] = 'kangaroo'
Animals[9] = 'tiger'

def SortDescending():
    global Animals
    #DECLARE ArrayLength : INTEGER
    #DECLARE Temp : STRING
    ArrayLength = len(Animals)
    for X in range(ArrayLength-1):
        for Y in range(ArrayLength-X-1):
            if Animals[Y][0:2] < Animals[Y+1][0:2]:
                temp = Animals[Y]
                Animals[Y]= Animals[Y+1]
                Animals[Y+1] = temp

SortDescending()
for animal in Animals:
    print (animal)

