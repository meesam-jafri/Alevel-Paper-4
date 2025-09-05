#Write a recursive function sum_of_digits(n) that returns the sum of digits of a given positive integer n.
result = 1
def sum_of_digits(n):
    if n == 1:
        return 1
    return n + sum_of_digits(n-1)


#past paper question
def Unknown(x,y):
    if x < y:
        print((x+y)*2)
    elif x==y:
        return 1
    else:
        print(x+y)
        return (Unknown(x-1,y) // 2)
    
Unknown()