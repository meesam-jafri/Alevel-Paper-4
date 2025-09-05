class Employee():
    #PRIVATE HourlyPay : REAL
    #PRIVATE Employee : STRING
    #PRIVATE JobTitle : STRING
    #PRIVATE PayYear2022 : ARRAY[0:51] OF REAL
    def __init__(self, HourlyPayP, EmployeeNumberP, JobtitleP):
        self.__HourlyPay = HourlyPayP
        self.__EmployeeNumber = EmployeeNumberP
        self.__JobTitle = JobtitleP
        self.__PayYear2022 = [0.0]*52

    def GetEmployeeNumber(self):
        return self.__EmployeeNumber
    
    def SetPay(self, WeekNum, HoursWorked):
        pay = self.__HourlyPay * HoursWorked
        self.__PayYear2022[WeekNum] = pay
    def GetTotalPay(self):
        total = 0.0
        for x in range(52):
            total = total + self.__PayYear2022[x]
        return total

class Manager(Employee):
    #PRIVATE BonusValue : REAL
    def __init__(self, HourlyPayP, EmployeeNumberP, JobtitleP,Bonusp):
        super().__init__(HourlyPayP, EmployeeNumberP, JobtitleP)
        self.__BonusValue = Bonusp

    def SetPay(self, WeekNum, HoursWorked):
        NewHours = HoursWorked + (HoursWorked * (self.__BonusValue/100))
        super().SetPay(WeekNum, NewHours)

#DECLARE EmployeeArray :ARRAY [0:7] AS EMPLOYEE
EmployeeArray = [None]*8
try:
    file = open('Employees.txt','r')
    nextdata = file.readline().strip()
    count = 0
    while nextdata != "":
        flag = False
        hourpay = float(nextdata)
        employeenum = file.readline().strip()
        x = file.readline().strip()
        for number in range(10):
            if x[:1] == str(number):
                flag = True
        if flag == True:
            y = file.readline().strip()
            EmployeeArray[count] = Manager(hourpay, employeenum, y,float(x))
        else:
            EmployeeArray[count] = Employee(hourpay,employeenum, x)
        nextdata = file.readline().strip()
        count +=1
    file.close()            
except IOError:
    print('file not found')



def EnterHours():
    try:
        file2 = open('HoursWeek1.txt', 'r')
        for x in range(8):
            EmployeeID = file2.readline().strip()
            hoursworked = float(file2.readline().strip())
            for y in range(8):
                if EmployeeArray[y].GetEmployeeNumber()== EmployeeID:
                    EmployeeArray[y].SetPay(1,hoursworked)
        file2.close()
    except:
        print("file not found")

EnterHours()
for count in range(8):
    employeenumber = EmployeeArray[count].GetEmployeeNumber()
    ANS = EmployeeArray[count].GetTotalPay()
    print(employeenumber , " ", str(ANS))