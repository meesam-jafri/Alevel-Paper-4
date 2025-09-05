# 9618 s23 p42 Q1

# (a)

#DECLARE Animals : ARRAY [0:9] OF STRING
global Animals
Animals = []
Animals.append("horse")
Animals.append("lion") 
Animals.append("rabbit") 
Animals.append("mouse") 
Animals.append("bird") 
Animals.append("deer") 
Animals.append("whale") 
Animals.append("elephant") 
Animals.append("kangaroo") 
Animals.append("tiger")

#b
def SortDescending():
    Arraylength = len(Animals)
    for X in range(0, Arraylength):
        for Y in range(0,Arraylength-X-1):
            if Animals[Y][0] < Animals[Y+1][0]:
                temp = Animals[Y]
                Animals[Y] = Animals[Y+1]
                Animals[Y+1] = temp

SortDescending()
for count in range(0, len(Animals)):
    print(Animals[count])

