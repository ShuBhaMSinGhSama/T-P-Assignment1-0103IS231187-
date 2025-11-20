#Name- Shubham Singh
#Enrollment - 0103IS231187
#BATCH – 5TH 
#TIMEING – 10:30 AM

#Basic If–Else Problems:  
#1. Write a program to check whether a number is positive, negative, or zero. 
n= int(input("enter any number"))
if n==0: 
  print("number is zero") 
elif n<0: 
  print("number is negetive") 
else: 
  print("number is positive") 

#2. Write a program to check whether a number is even or odd. n=int(input("enter any number")) 
if n==0: 
 	print("number is zero") 
elif n%2==0: 
 	print("number is even") 
else: 
 	print("number is odd") 


# 3. Write a program to check if a given year is a leap year or not. n=int(input("enter a year")) 
if n%4==0: 
    if n%100==0: 

        if n%400==0: 
            print(f"{n} is a leap year") 
        else: 
            print(f"{n} is a not leap year") 
    else:   	
         print(f"{n} is a leap year") 
else: 
    print(f"{n} is a not leap year") 

#4. Write a program to find the greatest of two numbers. 
a, b =map(int,input("enter two number").split())
if a>b:  	
    print(f'{a} is grater than {b}') 
elif a==b:  	
    print(f'{a} is equal to {b}') 
else: 
 	print(f'{b} is grater than {a}') 

#5. Write a program to check whether a person is eligible to vote (age >= 18). age=int(input("enter your age")) if age>= 18: 
age=int(input("enter your age")) 
if age>= 18: 
 	print('eligible to vote') 
else: 
  	print('not eligible to vote') 
       
#6. Write a program to check whether a given character is a vowel or consonant.
char = input("enter a charachter") 
li = ['a','e','i','o','u'] 
if char in li : 
 	print(f'{char} is a vowel') 
else: 
 	print(f'{char} is a consonant') 

#7. Write a program to check if a number is divisible by 5. 
n=int(input("enter any number")) 
if n%5==0: 
  	print(f'{n} is divisible by 5')
else: 
  	print(f'{n} is not divisible by 5') 

# 8. Write a program to determine whether a given number is a single-digit, two-digit, or more than two-digit number.
n=int(input("enter any number")) 
if n in range (-9,10): 
 	print('given number is single digit')
elif n in range(-99,-9) or n in range (10,100):  	
    print('given number is double digit')
else: 
 	print('given number has more than two digit') 
       
#9. Write a program to check whether a student has passed or failed (passing marks = 40). 
mark = int(input("enter your marks")) 
if mark<40: 
 	print('student has failed') 
else: 
 	print('student has passed') 
 	 
  
#10. Write a program to find whether the entered number is a multiple of both 3 and 7.
n=int(input("enter any number")) 
if n%3==0 and n%7==0: 
 	print(f'{n} is a multiple of both 3 and 7')
else : 
 	print(f'{n} is not a multiple of both 3 and 7') 

#Ladder If & Nested If: 
  
#1. Write a program to find the greatest among three numbers.
num1 ,num2 ,num3 = map(int,input('enter three numbers').split()) 
if num1>num2 and num1>num3: 
 	print(f'{num1} is greatest amoung given numbers.') 
elif   num2>num1 and num2>num3: 
  	print(f'{num2} is greatest amoung given numbers.') 
elif   num3>num1 and num3>num2: 
 	print(f'{num3} is greatest amoung given numbers.') 
else : 
 	print('all numbers are equal') 
  
#2. Write a program to classify a person based on age: #   Child (<13), Teenager (13-19), Adult (20-59), Senior (60+). 
age = int(input('enter your age'))
if age < 13: 
 	print("you are classified as a child") 
elif age in range (13,20)  :  	
	print("you are classified as a teenager") 
elif age in range (20,60): 
 	print("you are classified as a Adult") 
else : 
    print("you are classified as a senior") 
	
#3. Write a program to assign grades based on marks: 
#90-100: A,  
#75-89: B,  
#50-74: C,  35-49: D,  <35: 
marks = int(input('enter marks')) 
if marks in range (90,101): 
 	print('Grades = A') 
elif marks in range (75,90): 
 	print('Grades = B') 
elif marks in range (50,75): 
 	print('Grades = C') 
elif marks in range (35,50): 	  	
	print('Grades = D') 
elif marks<35: 
    print('Failed9876') 
else : 
    print('enter correct marks between 0 to 100') 
  
#4. Write a program to check the type of triangle (equilateral, isosceles, or scalene) based on sides. 
sid1,sid2,sid3 =  map(int,input('enter length of each side of triangles').split()) 
if sid1==sid2 and sid1==sid3: 
 	print('Triangle is equilateral') 
elif sid1==sid2 or sid1==sid3 or sid2==sid3 : 
 	print('Triangle is Isosceles') 
else 	: 
 	print('Triangle is Scalene') 

#5. Write a program to check if a character is uppercase, lowercase, digit, or special symbol.
char = input('Enter a single character: ')

if len(char) == 1:   # Ensure it's exactly one character
    if char.isdigit():
        print('Given character is a digit')

    elif char.islower():
        print('Given character is a lowercase letter')

    elif char.isupper():
        print('Given character is an uppercase letter')

    else:
        print('Given character is a special symbol')

else:
    print('Enter a valid single character!')

 	 
  
  
#6. Write a program to calculate electricity bill based on units: 
#Up to 100 units: ₹5 per unit, 
#101–200 units: ₹7 per unit, #Above 200 units: ₹10 per unit. 
unit = int(input('Enter units used: '))
amt = 0

if 0 <= unit <= 100:
    amt = unit * 5
    print(f'Bill amount is ₹{amt}')

elif 101 <= unit <= 200:
    amt = (unit - 100) * 7 + 500
    print(f'Bill amount is ₹{amt}')

elif unit > 200:
    amt = (unit - 200) * 10 + 1200
    print(f'Bill amount is ₹{amt}')

else:
    print('Enter a valid number of units')
	
#7. Write a program to determine the largest of four numbers using nested if. 
num1, num2, num3, num4 = map(int, input('Enter four numbers: ').split())

if num1 > num2:
    if num1 > num3:
        if num1 > num4:
            print(f'{num1} is greatest')
        else:
            print(f'{num4} is greatest')
    else:   # num3 >= num1
        if num3 > num4:
            print(f'{num3} is greatest')
        else:
            print(f'{num4} is greatest')

else:  # num2 >= num1
    if num2 > num3:
        if num2 > num4:
            print(f'{num2} is greatest')
        else:
            print(f'{num4} is greatest')
    else:  # num3 >= num2
        if num3 > num4:
            print(f'{num3} is greatest')
        else:
            print(f'{num4} is greatest')

  
#8. Write a program to check if a given year is a century year and also a leap year. 
num1, num2, num3, num4 = map(int, input('Enter four numbers: ').split())

if num1 > num2:
    if num1 > num3:
        if num1 > num4:
            print(f'{num1} is greatest')
        else:
            print(f'{num4} is greatest')
    else:   # num3 >= num1
        if num3 > num4:
            print(f'{num3} is greatest')
        else:
            print(f'{num4} is greatest')

else:  # num2 >= num1
    if num2 > num3:
        if num2 > num4:
            print(f'{num2} is greatest')
        else:
            print(f'{num4} is greatest')
    else:  # num3 >= num2
        if num3 > num4:
            print(f'{num3} is greatest')
        else:
            print(f'{num4} is greatest')

 	 
#9. Write a program to classify BMI value: Underweight (<18.5), Normal (18.5-24.9) 
#  , Overweight (25-29.9),  Obese (30+).
import numpy as np

bmi = float(input('Enter a BMI value: '))

if bmi < 18.5:
    print('Classified as Underweight')

elif 18.5 <= bmi < 25.0:
    print('Classified as Normal')

elif 25.0 <= bmi < 30.0:
    print('Classified as Overweight')

else:
    print('Classified as Obese')


#10. Write a program to display the smallest number among three using nested if. 
num1, num2, num3 = map(int, input("Enter three numbers: ").split())

if num1 < num2:
    if num1 < num3:
        print(f"{num1} is smallest")
    else:
        print(f"{num3} is smallest")
else:
    if num2 < num3:
        print(f"{num2} is smallest")
    else:
        print(f"{num3} is smallest")


#For Loop Problems:
#1. Write a program using a for loop to print all Armstrong numbers between 100 and 999. 
#  (Armstrong number:  sum of cubes of digits equals the number itself. Example: 153 => 1³+5³+3³ = 153). 
print('Following are Armstrong numbers between 100 and 999:')

for digits in range(100, 1000):
    a = 0
    for i in str(digits):
        a += int(i) ** 3

    if a == digits:
        print(digits)

  
#2. Write a program to generate and display the first n prime numbers using a for loop. 
n = int(input('Enter how many prime numbers you want: '))
print(f'First {n} primes are:')

i = 2     # number to check for prime
k = 0     # count of primes found

while k < n:
    a = 0
    for j in range(1, i + 1):
        if i % j == 0:
            a += 1

    if a == 2:      # prime number has exactly 2 factors
        print(i)
        k += 1

    i += 1

  
#3. Write a program to display all numbers from 1 to 500 that are divisible by 3, 
#   but the sum of their digits  should not exceed 10. for i in range(1,501): 
for i in range(1, 501):
    if i % 3 == 0:           # divisible by 3
        s = 0
        for k in str(i):     # sum of digits
            s += int(k)

        if s <= 10:          # sum should not exceed 10
            print(i)



#4. Write a program using a for loop to print a pyramid of stars (*) of height n. Example for n=4:  
                          
#   * 
#  *** 
# ***** 
#*******
n = int(input("Enter the height of the pyramid: "))

for i in range(1, n + 1):
    print(" " * (n - i), end="")
    print("*" * (2 * i - 1))

  
#5. Write a program to accept a string and check whether it is a pangram (contains all 26 alphabets at least once)  using a for loop. 
ch = input('Enter a sentence: ')
li = []


for i in ch.lower():
    if i.isalpha() and i not in li:
        li.append(i)


if len(li) == 26:
    print('It is a pangram')
else:
    print('It is not a pangram')

 	 
  
#6. Write a program using a for loop to print all twin primes between 1 and 100. #   (Twin primes: pairs of prime  numbers with a difference of 2, e.g., (3,5), (11,13)). 
# Function to check prime
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

primes = []
for i in range(1, 101):
    if is_prime(i):
        primes.append(i)

# Find twin primes
print("Twin primes between 1 and 100:")
for i in range(len(primes) - 1):
    if primes[i+1] - primes[i] == 2:
        print(f"({primes[i]}, {primes[i+1]})")

