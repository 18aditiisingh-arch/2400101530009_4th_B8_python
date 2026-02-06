#Q-6
for i in range(1,100):
    if(i%3==0 and i%5==0):
        print(i)

#Q-7
while(1==1):
    pn=input("Enter the number")
    if(pn=="quit"):
        break
    else:
        pn=int(pn)
        if (pn>0):
            print("number is positive")
        elif(pn<0):
            print("number is negative")

#Q-8
def calulator():
    u=int(input("Enter a number"))
    v=int(input("Enter a number"))
    o=input("To perform addition operation enter : 'add'\nTo perform subtraction operation enter : 'subtract'\nTo perform multiplication operation enter : 'multiple'\nTo perform division operation enter : 'divide'\n")
    match o:
        case "add":
            print("Addition of two number is",u+v)
        case "subtract":
            print("subtraction of two number is",u-v)
        case "multiple":
            print("Multiplication of two number is",u*v)
        case "divide":
            print("Division of two number is",u//v)
calulator()

#Q-9
def is_prime():
    flag=0
    Num=int(input("Enter a number"))
    for i in range(2,Num-1):
        if(Num%i==0):
            flag=1
    if(flag==1):
        print("False")
    else:
        print("Ture")
is_prime()

 #Q-10
game=int(input("Guess the number"))
g=10
if(game>g):
    print("Too high")
elif(game<g):
    print("Too low")
elif(game==g):
    print("Corret!")       
