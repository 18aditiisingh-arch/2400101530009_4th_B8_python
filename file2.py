#Q-6
u=input("enter a number")
v=input("enter a number")
print("u=",u,"v=",v)
d=u
u=v
v=d
print("u=",u,"v=",v)

#Q-7
temp=input("Enter temperature in celsius")
temp=float(temp)
far_temp=(temp*(9/5))+32
print("temperature in celcius = ",temp, "temperature in farenhite",far_temp)

#Q-8
r=input("Enter the radius")
r=float(r)
Area=3.14*(r*r)
print("Area of a circle whose radius is ",r, "=",Area)

#Q-9
P=int(input("Enter the principal"))
R=int(input("Enter the rate"))
T=int(input("Enter the time"))
SI=(P*R*T)/100
print("Simple interest", SI)

#Q-10
no=float(input("enter a number"))
ino=int(no)
dno = no-ino
print("The number is",no,"integer part is",ino,"decimal part is",dno)
