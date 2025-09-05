#/9618_w22_qp_42  Q1

#(a)

#DECLARE Jobs : ARRAY[0:99, 0:1] OF INTEGER
global NumberOfJobs
global Jobs

Jobs = []


#b

def Initialise():
    global Jobs
    global NumberOfJobs
    for item in range(99):
        Jobs.append([-1,-1])
    NumberOfJobs = 0

#c
def AddJob(Jobnum, Pri):
    global Jobs
    global NumberOfJobs
    if NumberOfJobs < 100:
        Jobs[NumberOfJobs][0] = Jobnum
        Jobs[NumberOfJobs][1] = Pri
        NumberOfJobs = NumberOfJobs +1
        print("Added")
    else:
        print("Not added")

#d

Initialise()
AddJob(12,10)
AddJob(526,9)
AddJob(33,8)
AddJob(12,9)
AddJob(78,1)

#e
def InsertionSort():
    global Jobs
    global NumberOfJobs

    for pointer in range(1,NumberOfJobs):
        holdPri = Jobs[pointer][1]
        holdNum = Jobs[pointer][0]
        holeposition = pointer

        while holeposition > 0 and Jobs[holeposition-1][1] > holdPri:
            Jobs[holeposition][0] = Jobs[holeposition-1][0]
            Jobs[holeposition][1] = Jobs[holeposition-1][1]
            holeposition = holeposition -1
        
        Jobs[holeposition][0] = holdNum
        Jobs[holeposition][1] = holdPri





def PrintArray():
    for i in range(NumberOfJobs):
        print(Jobs[i][0] , " priority ", Jobs[i][1] )


#g
InsertionSort()
PrintArray()
