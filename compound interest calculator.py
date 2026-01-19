# we're going to use the while loop for this calculator task

p = 0
i = 0
t = 0

while p <=0 :
    p = float(input("enter the principle amount: "))
    if p<=0 :
        print("you cant enter the value equal to or below zero")

while i <=0 :
    i = float(input("enter the rate of interest amount: "))
    if i<=0 :
        print("you cant enter the value equal to or below zero")

while t <=0 :
    t = int(input("enter the time in years amount: "))
    if t<=0 :
        print("you cant enter the value equal to or below zero")


total = p*pow((1+i/100),t)
print(f"the total is {total:.2f} after {t} years")