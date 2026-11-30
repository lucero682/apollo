#Lucero arce

amount= float(input("how many dollers do you have"))

penny=.01
dime =.10
nickle=.05
querter=.25

print(f"you have {amount:.2} dollers to spend")

cost = float(input("how much is the candy bar"))


if(amount<cost):
    print("you do not have enough to buy the candy bar")

change = amount - cost

if change == 0:
    print ("no change return")

print(f"you will get {change:.2f} in change")

numq = change//querter
left = change%querter

numd = left//dime
left = left%dime

numn= left//nickle
left= left%nickle

nump= left//penny

print("querters:",numq," dimes:",numd, " nickles:",numn, " pennies:",nump)

keep = input("do you wich to continue y to contiue,q to quit")

if keep in ["Y", "y"]:
    print("you have desided to continue")
elif keep in ["Q", "q"]:
    print("you have desided to quit")
else:
    print("error")

#change in the program



