Stack = [None] * 5
TopPointer = -1  # Points to the top of the stack
MaxSize = 5

def PUSH():
    global Stack,TopPointer,MaxSize
    if TopPointer == MaxSize-1:
        print('stack full')
    else:
        data = input('ENTER data to add :')
        TopPointer +=1
        Stack[TopPointer] = data

def POP():
    global Stack,TopPointer,MaxSize

    if TopPointer == -1:
        print('Stack is empty')
    else:
        print(Stack[TopPointer])
        Stack[TopPointer] = None
        TopPointer -= 1


PUSH()
PUSH()
POP()
print(Stack)
