#DECLARE StackData : ARRAY[0:9] AS INTEGER
#DECLARE StackPointer : INTEGER
global StackPointer
StackData = [0,0,0,0,0,0,0,0,0,0]
StackPointer = 0

def Output():
    global StackPointer
    global StackData
    temp = StackPointer
    while StackPointer != 0:
        StackPointer = StackPointer -1
        print (StackData[StackPointer])
    StackPointer = temp

def Push(data):
    global StackPointer
    global StackData

    if StackPointer>9:
        return False
    else:
        StackData[StackPointer] = data
        StackPointer = StackPointer +1
        return True
    
for count in range(11):
    DATA = int(input('enter a number:  '))
    result  = Push(DATA)
    if result == True:
        print('data added')
    else:
        print('stack is full')
Output()

def Pop():
    global StackPointer
    global StackData
    if StackPointer == 0:
        return -1
    else:
        StackPointer = StackPointer -1
        element = StackData[StackPointer]
        return element

Pop()
Pop()
