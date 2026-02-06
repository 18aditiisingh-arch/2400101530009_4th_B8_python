#Q-1
salary=int(input("Enter salary"))
if (salary<30000):
    tax=(salary*5)/100
    print("Tax rate is 5% and the amount paid is ",tax)
elif (salary<70000):
    tax=(salary*15)/100
    print("Tax rate is 15% and the amount paid is ",tax)   
else:
    tax=(salary*25)/100
    print("Tax rate is 25% and the amount paid is ",tax)

#Q-2
def even(a,b):
    for i in range(a,b+1):
        if (i%2==0):
            print(i)

a=int(input("enter a number"))
b=int(input("enter a number"))
even(a,b)

#Q-3
def digit():
    num=int(input("Enter a number"))
    print("Digits of the number is")
    while(num>0):
        print(num%10)
        num=num//10
digit()    

 #Q-4
def count():
    n=int(input("Enter a number"))
    print("Number of digits are ")
    count=0
    while(n>0):
        count=count+1
        n=n//10
    print(count)
count()      

#Q-5
def SUM():
    no=int(input("Enter a number"))
    print("Digits of the number is")
    sum=0
    while(no>0):
        x=no%10
        sum=sum+x
        no=no//10
    print("Sum of the digits are",sum)
SUM()    

