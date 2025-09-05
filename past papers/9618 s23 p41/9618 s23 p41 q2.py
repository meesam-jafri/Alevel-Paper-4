
#Q2
class Vehicle:

#(a)(i)
    #PRIVATE ID :STRING
    #PRIVATE MaxSpeed :INTEGER
    #PRIVATE IncreaseAmount : INTEGER
    #PRIVATE CurrentSpeed : INTEGER
    #PRIVATE HorizontalPosition :INTEGER
    def __init__(self, IDP, MaxSpeedP, IncreaseAmountP):  
        self.__ID = IDP
        self.__MaxSpeed = MaxSpeedP
        self.__IncreaseAmount = IncreaseAmountP
        self.__CurrentSpeed = 0
        self.__HorizontalPosition = 0


#(ii)
    def GetCurrentSpeed(self):
        return self.__CurrentSpeed
    
    def GetIncreaseAmount(self):
        return self.__IncreaseAmount
    
    def GethorizontalPosition(self):
        return self.__HorizontalPosition
    
    def GetMaxSpeed(self):
        return self.__MaxSpeed
#(iii)    
    def SetCurrentSpeed(self,CS):
        self.__CurrentSpeed = CS

    def SetHorizontalPosition(self, HP):
        self.__HorizontalPosition = HP
#(iv)
    def IncreaseSpeed(self):
        self.__CurrentSpeed = self.__CurrentSpeed + self.__IncreaseAmount
        if (self.__CurrentSpeed > self.__MaxSpeed) :
            self.__CurrentSpeed = self.__MaxSpeed
        
        self.__HorizontalPosition = self.__HorizontalPosition + self.__CurrentSpeed

    def OutputProcedure1(self):
        print("Current Speed: " , self.__CurrentSpeed)
        print("Current Horizontal Position: ", self.__HorizontalPosition)

#(b)(i)
class Helicopter(Vehicle):
    #Private VericalPosition : INTEGER
    #Private VerticalChange : INTEGER
    #Private MaxHeight : INTEGER
    def __init__(self, IDP, MaxSpeedP, IncreaseAmountP, VerticalChangeP, MaxHeightP):
        super().__init__(IDP,MaxSpeedP, IncreaseAmountP)
        self.__VerticalChange = VerticalChangeP
        self.__MaxHeight = MaxHeightP
        self.__VerticalPosition = 0

#(ii)
    def IncreaseSpeed(self):
        super().IncreaseSpeed() #calling IncreaseAmount from parent class vehicle

        self.__VerticalPosition = self.__VerticalPosition + self.__VerticalChange
        if self.__VerticalPosition > self.__MaxHeight :
            self.__VerticalPosition = self.__MaxHeight

#(c)
    def OutputProcedure(self):
        super().OutputProcedure1() #calls from vehile to print speed and horizontal procedure
        print("Current Vertical Position: ", self.__VerticalPosition)


#(d)(i)
#MAIN PROGRAM
Car = Vehicle("Tiger", 100, 20)
Heli = Helicopter("Lion", 350, 40, 3, 100)

#(ii)
Car.IncreaseSpeed()
Car.IncreaseSpeed()
Car.OutputProcedure1()

Heli.IncreaseSpeed()
Heli.IncreaseSpeed()
Heli.OutputProcedure()