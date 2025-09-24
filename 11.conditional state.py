# Program to find the area of a circle

# Take radius input from the user
radius = float(input("Enter the radius of the circle: "))

# Formula for area of circle = π * r^2
area = 3.14159 * radius * radius

print("The area of the circle is:", area)

#area of the triangle

height = float(input("enter the height: "))

base = float(input("enter the base: "))

AOT = 1/2*height*base

print("area of the triangle: ",AOT)

#area of square

side=float(input("enter the side value: "))

AOS=side*side

print("area of square is: ",AOS)

#area of rectangle

length=float(input("enter the length value: "))

breadth=float(input("enter the breadth value: "))

height=float(input("enter the height value: "))

AOR=length*breadth*height

print("enter the area of the rectangle: ",AOR)

#square of the number

x=float(input("enter the number: "))

square=x*x

print("the square of the number is: ",square)

#cube of the number

y=float(input("enter the number: "))

cube=y**3

print("the cube of the number: ",cube)

#find the number wheather it is even or odd

number=int(input("enter the number: "))
if number%2==0:
    print("number is even")
else:
    print("number is odd")

#eligibility for voter id


age=int(input("enter the age: "))
if age>=18:
    print("eligible for voter id")
else:
    print("not eligible for voter id")
    
#to find the leap year

year=int(input("enter the year: "))
if (year%4==0 and year%100!=0) or year%400==0:
    print("it is a leap year")

else:
    print("it is not a leap year")
    
    
    