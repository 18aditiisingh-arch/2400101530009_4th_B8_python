#Q-1
name=input("enter your name")
age=input("enter your age")
print("Hello!",name, ", you are" ,age,"years old!")

#Q-2
x=int(input("ENTER A NUMBER"))
y=int(input("ENTER A NUMBEr"))
sum=x+y
diff=x-y
pro=x*y
quo=x/y
print("SUM = " ,sum, "\ndiff is ", diff, "\nProduct is ", pro, "\nQuotent is", quo)

#Q-3
a=input("Enter a integer")
b=input("Enter a interger again")
c=input("enter a float")
a=float(a)
b=float(b)
c=float(c)
print(type(a),type(b),type(c))
avg=(a+b+c)/3
print("Average is", avg)

#Q-4
num=input("Enter a string")
num=int(num)
print("num-", type(num))
num=float(num)
print("num-", type(num))
num=str(num)
print("num-", type(num))

#Q-5
x=10+3*2**2 #operator precedence
print(x)

