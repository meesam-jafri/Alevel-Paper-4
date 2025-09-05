while True:
    num = int(input("Enter a number between 1 and 10: "))

    if num < 1 or num > 10:  
        print("Please enter a valid number between 1 and 10")      
        
    else:
        print("Multiplication table for ", num)
        ans = 0
        for count in range(1, 11):
            ans = num * count
            print(f"{num} x {count} = {ans}")
                   
        response = input("Do you want to print table of another number?  (yes/ no)   :")    
        if response != "yes":
            break

print("you are out of the infinite loop")
