'''name = "ranga" #str
date = 99.0 #float
age = 24 #int
bool = True #bool

a = 25
print(type(a)) # int
print(a)

b= "ranga"
print(type(b)) # str
print(b) # "ranga"

v = 10j
print(type(v)) # complex

c = "ranga"
print(type(c)) # str

a = True
b = False
print(type(a))
print(type(b)) # bool 
'''

'''a = "positivety"

print(a[4])
print(a[4:7])
print(a[0:10:2])
print(a[0:10:1]) # str slicing  ''' 

'''a = 12
a = str(a)
print(type(a)) # str conversion

a = "12"
a = int(a)
print(type(a)) # int conversion

a = 12.5 
a = bool(a)
print(type(a)) 
print(bool(a))            # bool conversion

a = 0 
a = bool (a)
print(type(a))
print(bool(a))                     # bool conversion
'''

'''a = 12 
print(12/4)
print (type(12/4)) 
print(type(a))
# print (type(output)) # float conversion'''

'''name = "ranga"
age = 23 

print (name,age)
print (f"my name is {name} and my age is {age}") # string concatenation
# f is the format specifier which is used to concatenate the string and variable values.\
# in simple words f is formatting string      
'''       
'''age = input ("hello what is your age")   
print (age)

age = int(input ("hello what is your age"))
print (age)  ''' 
# for aleady converted int value we can use int() function to convert the input string to integer

'''a = 13 
b = 25 

print(a+b) # addition
print(a-b) # subtraction
print(a*b) # mutiplication
print(a/b) # division
print(a//b) # floor division
print(a%b) # modulus
print(a**b) # exponentiation
'''
''' compound assignment operators
 a = 10
 a += 5 # a = a + 5
 a += 10 
 a += 20
 print(a) # 45
 
 a -=
 a *=
 a /=
 a //=
 a %=
 a **=
 '''
  
# comparison operators
'''a = 12.2
b = 12
print(a==b) # equal to
print(a!=b) # not equal to
print(a>b) # greater than
print(a<b) # less than
print(a>=b) # greater than or equal to
print(a<=b) # less than or equal to


# asccii values
print(ord("A")) # 65
print(ord("B")) # 66
print ("A"> "B") # False
print ("B">"A") # True  
print ("A"<"B") # True
print ("ABC">"BCD") # False
'''
'''
# logical operators 
# two type of comparison operators are used in logical operators
a = 10
b = 20
print(a and b) # 20
print(a or b) # 10
print(not a) # False

print(123 > 100 and 34 == 34 and 45< 90 and 12 > 20 ) # True
print(123 > 100 or 34 != 34) # True
print(12 != 12 or 23 == 45 or 47 == 65 or 20 > 5 or 12< 20 ) # True
print(not 123 > 100) # False

print(126>130) # False
print((456 == 456) != (235 == 236)) # True
print(12 < 10 or 45 == 56 or 69 >70 or 5 != 13) # False
print(not 12 < 10 or 45 == 56 or 69 >70 or 5 != 13) # True
print(True and bool(0)) # False '''
'''
#if else statement
a= 13

if a > 10:
    print(" i will do task a")
else:
    print("i will do task b")
    
    
money = int(input("enter the money you have:-"))

if money == 10:
    print("you can have ball pen")
    
else:
    print("you can have gel pen")


money = int(input("enter the money you have:-"))

if money == 10:
    print("you can have ball pen")
    
elif money == 20:
    print("you can have gel pen")
    
    
else:
    print("you can have tramax pen")
    
''' 

'''''
money = int(input("enter the money you have:-"))

if money == 10:
    print("you can have ball pen")
    
elif money == 20:
    print("you can have gel pen")
    
elif money == 30:
    print("you can have marker pen")
    
elif money == 40:
    print("you can have sketch pen")
    
elif money == 50:
    print("you can have color pen")
    
    
else:
    print("you can have bunch of pen")

'''


# accept two numbers and print the greatest btween them
'''
a = int(input("enter the first number:-"))
b = int(input("enter the second number:-"))

if a > b:
    print("the greatest number is:-", a)
else:
    print("the greatest number is:-", b)
    
a = int(input("enter the first number:-"))
b = int(input("enter the second number:-"))

if a > b:
    print(f"{a} is greater than {b}")

elif a < b:
    print(f"{b} is greater than {a}")   
    
else:
    print("both numbers are equal")
    
'''
# accept the gender form user as char and print the respective greeting message
'''''
gender = input("enter your gender as character (m or f):-")

if gender == "m":
    print("hello sir")
    
elif gender == "f":
    print ("hello madam")
    
else:
    print("unidentified gender") 

gender = input("enter your gender as character (m/f):-")

if gender == "m" or gender == "M":
    print("hello sir")
    
elif gender == "f" or gender == "F":
    print ("good morning madam")
    
else:
    print ("unknown gender")
    '''
    
# accept the integer and check whether it is an even number or odd
''''
num  = int(input("please tell your number:-"))

if num%2 == 0:
    print("even number")
else:
    print("odd number") '''
    
# accept name and age from the user check if the user is a valid voter or not
''''
name = input("enter your name:-")
age = int(input("enter your age:-"))

if age >= 18:
    print(f"hello {name} you are a valid voter")
    
#elif age <= 18:
 #   print(f"hello {name} your are not a valid voter") 
    
else:
    print(f"hello {name} you are not valid voter u can vote after 18 year")

'''

# accept a year and check if it a leap year or not 
'''''
year = int(input("tell your year:-"))

if year %100 == 0  and year % 400 == 0 :
    print("its a leap  year")
    
elif year % 100 != 0 and year %4 == 0:
    print("its a leap year")

else:
    print("it a normal year")
    
'''

# if - elif ladder
'''
temp = int(input("tell the temprature:-"))

if temp <0:
    print ("freezing cold")

elif temp >=0 or temp <10:
    print("very cold")

elif temp >=10 or temp <20:
    print("cold")
    
elif temp >=20 or temp <30:
    print("pleasent")
    
elif temp >=30 or temp <40:
    print("hot")

elif temp <40:
    print("very hot")
    
else:
    print("temprature is very very high")
'''

# for loop
''''
a = range(1,50,1)      # range function 
for i in a:
    print(i) 
    
for i in range(1,11,1):
    print(i)

for i in range(11,0,-1):
    print(i)
'''
'''''
for i in range (9,91,9):
    print(i)

for i in range (4,41,4):
    print(i)

for i in range (5,51,5):
    print(i)
'''
'''''

a = int(input("tables for math:-"))

for i in range(a,a*10+1,a):
    print(i)
 

a =int(input("tables for math:-"))

for i in range(a,a**10+1,a):
    print(i)
 
'''

''''

a = "ranga nanga"
print(len(a))

for i in range(11):
    print(a[i])


a = " ranga nanga company"
print(len(a))

for i in range(20):
    print(a[i]) 
    
a=" ranga nanga company"    
    
for i in range(len(a)):   # length statement
    print(a[i]) '''

''' 
for i in range (1,21):
    if i == 15:
        break
    else:
        print(i)     # break statemment
     
        
for i in range (1,21):
    if i == 15:
        continue
    else:
        print(i)  # continues statement 
        

for i in range (1,21):
    if i == 15 or i == 16:
        continue
    else:
        print(i)


for i in range (1,21):
    if i == 87:
        print("break is excuted")
        break
        print(i)
    else:
            print ("break is not excuted")'''

'''
for i in range (1,21):
    if i == 34:
        print("break is excuted")
        break
    print(i)
    
else:
    print("break is not excuted")  ''' # else  statement
    
    
# accept an integer and print hello world n times  # question solve
''''
n = int(input("please tell me number "))

for i in range(n):
    print("hello world ")
    
# print natural number up to n 

n = int (input("tell ur number:-"))

for i in range(1,n+1):
    print(i)


# reverse for loop n to 1 

n = int (input("tell the  number"))

for i in range (n,0,-1):
    print(i)
    
'''


# take a number as input and print its table 
'''''
n = int (input(" math table:"))

for i in range(1,11):
    print(f"{n} * {i} = {n*i}")

a =int(input("tables for math:-"))

for i in range(a,a*10+1,a):
    print(i)
'''

# sum up to n terms
'''''
sum = 0 
sum = sum + 1
sum = sum + 2
sum = sum + 3
sum = sum + 5

print(sum)

'''
'''''
n = int(input(" add the number:-"))

sum = 0

for i in range(1,n+1):
    sum = sum + i

print(f"your sum is {sum}")


n= int(input("add the number:-"))
sum=0
for i in range(1,n+1):
     sum = sum+ i
     
print(f"your sum is {sum}")



# factorial of a number

n= int(input("add the number:-"))
fac= 1
for i in range(1,n+1):     
     fac = fac * i
     
print(f"your factorial is {fac}")

'''
'''''
# print the sum of all even and odd number in range separately

n = int(input("tell your number:-"))

even = 0
odd = 0

for i in range(1,n+1):
     if i%2 == 0:
         even = even + i
else:
    odd = odd + i 
    
    print(f"your even and odd number {odd} , {even}")
    
    '''

# print all the factors of the number
'''''
n = int(input("tell ur factorial:-"))

for i in range(1,n+1):
    if n%i == 0:
        print(i)

'''

# accept a number and check if it a perfect number or not a number whose sum of factors is equal to the number it self
'''''
n = int(input("tell ur number:-"))
sum = 0 
for i in range(1,n):
    if n%i == 0:
        sum = sum + i
        
print(sum)
        
if sum == n:
    print("your number is perfect")
    
else:
    print("not perfect number")
    '''
    
# check wether the number is prime or not
'''''
n = int(input(" check ur number is prime or not:-"))
count = 0
for i in range(1,n+1):
    if n%i == 0:
        count = count + 1
        
if count == 2:
    print(" yr number is prime ")

else:
    print("yr number is not number")
'''

# reverse string without using in bulid functions.
'''''
a = "ranga naga"
print(a[::-1])


a = "ranganaga"
b = "ranga is not naga"
print(a+b)
'''
'''''
a = "ranganaga"

for i in range(len(a)-1,-1,-1):
    
    #print(i)
    #print(a[i])
    '''
'''''
a = "ranganaga"
b = ""
for i in range(len(a)-1,-1,-1):
    b = b + a[i]
    print(b)
'''   

# check string is pallindrome or not 
'''''
a = "naman" "ranganaga"
b = ""
for i in range(len(a)-1,-1,-1):
    b = b + a[i]

if b == a:
    print("your string is pallindrome")
else:
    print("your string is not pallindrome")
'''

# count all letter , digit , special sybool given in string
'''''
a = "dad34yy18#$q@#$y"
char= 0
dig = 0
special = 0 
for i in a:
    if i.isdigit():
        dig +=1
    elif i.isalpha():
        char+=1
    else:
        special +=1
    
print(f"your digit are {dig}\nyour alhabets are {char}\nyour special charaters are{special} ")
'''
#print(dir(str))

# while loop 
'''''
a = 1
while a <= 30:
    print(a)
    a = a + 1
 '''
 
 # while loop question 
 
 # seperate each digit of a number and print it on the new line 
'''''
a = int(input("tell your number :-"))
while a > 0:
    print(a % 10)
    a = a// 10
a = 256

while a > 0:
    print(a % 10)
a = a //10
'''''    

# accept a number and print its reverse
'''''
a = int (input("tell your number :-"))
rev=0 
while a > 0:
     rev = rev *10 + a % 10
     a =a//10
print(rev)
  '''  

# accept a number and check if it a pallindromic number 
'''''
a = int (input("tell your number :-"))
copy = a
rev = 0 
while a > 0:
    rev = rev * 10 + a % 10
    a =a//10
    
if copy == rev:
    print(" pallindromic number")
else:
    print("not pallindromic number")
'''

# create a random number guessing game with python
'''''
import random

num =random.randint(1,50)
print (num)
'''

'''''
import random
num = random.randint(1,10)

tries = 0 

while True:
    guess = int(input("your right number is between 1 to 10 :-"))

    if num == guess:
        tries += 1
        print(f"you are right you guessed number {tries} tries")
        break
    elif num < guess:
        print("go litttle lower")
        tries += 1
    elif num > guess:
        print("go little higher")
        tries += 1
    else:
        tries += 1
        print("you are wrong")
    
'''

# functions
'''''
def ranga():
    print("aaj kam kiya ki nhi ranga")

ranga()
'''
'''''
def sum (a,b):
    print(f"the sum of {a+b}")
    
sum (12,12)
sum (11,11)
'''
'''''
def hello (name , age):
    print(f"your name is {name} and  your age is {age} ")

#hello ("ranga",22)

hello (age = 22 , name = "ranga")  # key word argument
'''''
'''''
def sum(a=1,b=2):
    print(f"the sum is {a + b}")

sum()

def sum(a,b=2):    # defalut paramenter
    print(f"the sum is {a + b}")

sum(4,4) # defalut argument replace



def pallindrome(st):
    rev = ""
    for i in range (len(st)-1,-1,-1):
        rev = rev + st[i]
        
    if rev == st:
        print(f"{st} is a pallindromwe")
        
    else:
        print(f"{st} is not a pallindrome ")
        
pallindrome("naman")
pallindrome("ranga")

def hello ():
    return "hello how are u"
print(hello())
'''


# data structures

# list 
'''''
a = [12 , 13,14,15,16 ,34.5]

#1st  way using index
 
for i in range (len(a)):
    print(a[i]) 
    #print(a)

# 2nd way directly on values 

for i in a:
    print(i)
'''


# print positive and negative elements of an list 
'''''
l  = [-45,33,-43,53]
print("positive elements are ")
for i in l:
    if i >= 0:
        print(i)
print ("negetive elements are")
for i in l:
    if i <= 0:
     print(i)
     '''
# mean of list elements
'''''
l = [13,3,31,43]

sum = 0 
for i in l:
    sum = sum + i 
print(sum/len(l))
'''


# find the greatest element and print its index too
'''''
l = [1213,324,4241,4156,5647568]
largest = l[0]
index = 0 
for i in range(len(l)):
    if l[i] > largest:
        largest = l[i]
        index = i
print(f"your largest number is {largest} your index is {index}")
  '''  

# find the second greatest element
'''
l = [ 12,22,15,65,88]

largest = l[0]
sec_largest = l[0]
index = [0]
for i in l:
    if i > largest:
        sec_largest = largest
        largest = i
    elif i > sec_largest:
        sec_lagrest = i

for i in range (len(l)):
    index =i
print(f"{sec_largest}, {largest},your index is {index}")

'''
'''''
# check if list is sorted or not 
a = [12,21,42,53]

for i in range(len(a)-1):
    if a[i] < a[i+1]:
        continue
    else:
        print("your list is not sorted")
        break
else:
    print("your list is sorted")
    
    '''

# tuple
'''''
a = (1,2,3,424,424,552,554,63)

for i in a:
    print(i)

for i in range(len(a)):
    print(a[i])
    
a = (1,2,3,424,424,552,554,63)

index = a.index(424)
print(index)

count = a.count(554)
print(count)

'''
# set 
'''''
a = {1,2,3,4,5}
#a.clear()
#a.discard(4)  # methods
#a.pop()
#a.remove(2)
print(a)



a = {1,2,3,4,5}
b = {5,3,6,7,8,9}

#s= a.symmetric_difference(b) s = a^b
#s = a.difference(b) s = b-a
# s = a.intersection(b) s = a&b
print(s)

#s= a.union(b) s = a|b 
'''

# dictionary
'''''
d = {10:100,20:200,30:300,40:400,50:1100}
#d = {key:values}
print(d[50])

d = {10:100,20:200,30:300,40:400,50:1100}
#d.update ({50:220})
#d[10] = 120 # updateing
#d[60] = 600 #creating
#del d[30] # deleteing
print (d)


d = {10:100,20:200,30:300,40:400,50:1100}
for i in d:
    #print(i)
    print(d[i])

d = {10:100,20:200,30:300,40:400,50:1100}
for i in d.values():
for i in d.keys():
    print(i)
'''

#help(dict)
'''''
# write a python script to merge two python dictionaries
a1 = {10:100,20:200,30:300,40:400}
a2 = {50:500,60:600}

for i in a2:
    a1[i] = a2[i]
print(a1)

#write a python programmming to sum all the values in a dictionary
a1 = {10:100,20:200,30:300,40:400}
sum = 0 
for i in a1:
    sum = sum + a1[i] 
print(sum)


# count the frequancy of each element in list

a = [1,1,1,2,2,3,3,3,4,4,5,6,6,1,2,3,5,4,5,6]

d = {}

for i in a:
    if i in d.keys():
        d[i] +=1
    else:
        d[i] = 1         
print(d)

#write a pyhton program to combine two dictionary by adding values for common keys
a1 = {10:100,20:200,30:300,40:400}
a2 = {50:500,60:600}

for i in a2:
    if i in a1.keys():
        a1[i] += a2[i]
        
    else:
        a1[i] = a2[i]
print(a1)    
'''

# exception handling
'''''
# try and excpet 
a = int(input("tell your og number :-"))

try:
    print(10/a)
    
except ZeroDivisionError:
    print("soory your gan*du cannot divide by 0")\
    
print ("ok i have done the divison")

# exception 
a = int(input("tell your og number :-"))

try:
    print(10/a)
    
except Exception as arr:
    print(f"soory your gan*du err as {arr}")
    
print ("ok i have done the divison")


#else
a = int(input("tell your og number :-"))

try:
    print(10/a)
    
except Exception as arr:
    print(f"soory your gan*du err as {arr}")
else:
    print("good there is no exception")    
print ("ok i have done the divison")


#finally
a = int(input("tell your og number :-"))

try:
    print(10/a)
    
except Exception as arr:
    print(f"soory your gan*du err as {arr}")
else:
    print("good there is no exception")    
finally:
    print("i will run no matter what")
    

print ("ok i have done the divison")


# raise

age = int(input("tell your age:-"))
try:
    
    if age <10 or age>18:
        raise ValueError("your age must be betewwn 10 to 18") 
    else:
        print("welcome to the club")
    
except Exception as err:
    print(f"an error occurd as{err}")
print("the club will start soon")
'''
''''
# file handling

p  = open(r'practice set.py')
print (p.read())

'''

# ooops in python
'''''
# class

class Factory:
    a = 12 # attribute
    
    def hello(self):     # method 
        print("how are you ")
        
    print("hello howe are you i am not fine bkl")
    
print(Factory().a)

Factory().hello()
'''
# object
'''''
class Factory:
    a = 12 # attribute
    
    def hello(self):     # method 
        print("how are you ")
        
    print("hello howe are you i am not fine bkl")
    
obj= Factory()
obj2 = Factory()
obj = Factory()
#obj.hello()
#print(obj.a)
'''

# constructor
'''''
class Factory:
    def __init__(self,material,zips,pockets):
        self.material = material
        self.zips = zips 
        self.pockets = pockets

    def show(self):
        print(f"kya re tera object {self.pockets}, {self.material}, {self.zips}")
        
puma = Factory("lether",3,4)
    
abibas = Factory("nylon",4,5)
    
puma.show()
abibas.show()  
'''

# attribute and methods
'''''
class animal:                  # class attribute
    
        def __init__(self,age):
        self.age=age  #instance attribute
        
    def show(self):   # instance method
        print(f"how are you your age is {self.age} ")
        
        
    @classmethod
    def hello(cls):
        print("how are you broda")
        
    @staticmethod
    def static():
        print("how atre you")
        

obj = animal(12)
obj.static()
obj.show()
obj.hello()

'''

#syntax of inheritance
'''''
class Factorymumbai: # parent class / superclass
    a = " i am an attribute mentioned inside Factory"
    def hello (self):
        print("hello i am a mentioned inside Factory")
        
class Factorypune(Factorymumbai):          # child class / sub class 
    pass

obj = Factorymumbai()
obj2 = Factorypune()
print(obj.a)
obj2.hello()
'''
# constructor in inheritance
'''''
class animal:
    def __init__(self,name):
        self.name = name   
        
    def show(self):
        print(f"hello your name is {self.name}")
        
class human(animal):
    pass


animal1 = animal("lion")
person1 = human("ranga")

person1.show()
'''

#
'''''
class animal:
    def __init__(self,name):
        self.name = name   
        
    def show(self):
        print(f"hello your name is {self.name}")
        
class human(animal):
    def __init__(self, name,age):
        super().__init__(name)       # super method or inheritance
        self.age = age
        
    def show(self):
        print(f"hello your name is {self.name} your age is {self.age}")

animal1 = animal("lion")
person1 = human("ranga",23)

person1.show()
'''

# sigle inheritance
'''
class animal:
    name1 = "lion"
    
class human:
    name2 = "ranga"

    
class robots(animal,human):
    name3 = "charli23"
    
obj = robots("charli23", 0)

print(obj.name1)
print(obj. name2)
'''
'''''
class animal:
    def __init__(self,name):
       pass
    
class human:
    def __init__(self,name,age):
        pass
    

    
class robots(human,animal):
    name3 = "charli23"
    
obj = robots("charli23", 0)
print(obj.name3)
'''
# multiple inheritance
'''''
class Factory:
    """Base factory class."""

    def __init__(self, material, zips):
        self.material = material
        self.zips = zips

    def describe(self):
        """Return basic factory details."""
        return {
            "material": self.material,
            "zips": self.zips,
        }

class BhopalFactory(Factory):
    """Factory implementation for Bhopal."""

    def __init__(self, material, zips, color):
        super().__init__(material, zips)
        self.color = color

    def describe(self):
        """Return Bhopal factory details."""
        details = super().describe()
        details["color"] = self.color
        return details

class PuneFactory(BhopalFactory):
    """Factory implementation for Pune."""

    def __init__(self, material, zips, color, pockets):
        super().__init__(material, zips, color)
        self.pockets = pockets

    def describe(self):
        """Return Pune factory details."""
        details = super().describe()
        details["pockets"] = self.pockets
        return details


obj = Factory.PuneFactory("cotton", 12, "blue", 4)
print(obj.describe())
            

'''''
'''''
class Factory:
    def __init__(self,material,zips):
        self.material = material
        self.zips = zips
        
class bhopalFactory(Factory):
    def __init__(self,material,zips,color):
        super().__init__(material,zips)
        self.color = color
        
class puneFactory(bhopalFactory):
    def __init__(self,material,zips,color,pocket):
        super().__init__(material,zips,color)
        self.pocket = pocket

obj = puneFactory("cotton", 12, "blue", 4)
  '''
  
  
  # polymorphis
  #over ridding
'''''  
class animal:
      def show(self):
          print("hello i am ranga")
          
class human(animal):
    def show(self):
        print("kya re kesa hey")
        
obj = human()
obj.show()
  '''        
        
# duck typing
'''''
class animal:
    def show(self):
        print("in the hold")
        
class human:
    def show(self):
        print("kesa hey re tu")
        
obj = animal()
obj2= human()

obj.show()
obj2.show()
'''

#encapsulation
''''
class Factory:
    a = "pune"
    
    def show(self):
        print("hello i maha leo")
        
        
obj = Factory()
print(obj.a)
'''
# public attributes and methods
'''
class Factory:
    a = "pune"
    
    def show(self):
        print("hello i maha leo")
class bhopal(Factory):
    def show2(self):
        print(super().a)
        
obj = bhopal()
obj.show2()


'''

#protected attributes and methods
'''''
class Factory:
    _a = "pune"
    
    def _show(self):
        print("hello i maha leo")

class bhopal(Factory):
    def show2(self):
        print(super()._a)
        
obj = bhopal()
obj.show2()
'''

#private attributes and methods
'''''
class Factory:
    __a = "pune"
    
    def __show(Self):
        print("kesa hey tu")
        
class sambhajinagar(Factory):
    def show2(self):
        print(super().__a)
        
obj = sambhajinagar()
obj.show2()

# to aacess 
class Factory:
    __a = "pune"
    def show(self):
        print(Factory.__a)
        
obj = Factory()
obj.show()



class demo:
    def __init__(self):
        self.name = "public memeber"     #public
        self._age = 21                   #protected
        self.__salary = 2000               # private
        
        
    def show(self):
        print("inside the class:")
        print("public:", self.name)
        print("protected:", self._age)
        print("private:", self.__salary)
        
'''
# abstraction
'''''
from abc import ABC, abstractmethod

class abstrat(ABC):
    @abstractmethod
    def perimeter(self):
        pass 
    
    @abstractmethod
    def area(self):
        pass
    
class square(abstrat):
    def __init__(self,side):
        self.side=side
        
    def perimeter(Self):
         print("i have")
                 
    def area(self):
         print(" have created")   
        
        
class circle(abstrat):
    def __init__(self,radius):
        self.radius=radius
        
        def perimeter(Self):
            print("i have")
            
        def area(self):
            print(" have created")
                  
obj = circle(8)
obj2 = square(12)
'''

# dunder methods
'''''
class animal:
    def __init__(self,name,age):
        self.name = name
        self.age = age
        
    def __str__(self):
        return f"tum kaise hoti tumhara naam kya hoti {self.name}"
    
    def __add__(self,other):
        return f"tum dono kuta sher ak hi hoti {self.age + other.age}"
    

obj = animal("kuta", 14)
obj2 = animal("sher", 11)

print(obj + obj2)
'''
'''''
class animal:
    def __init__(self,name,age):
        self.name = name
        self.age = age
        
    def __str__(self):
        return f"tum kaise hoti tumhara naam kya hoti {self.name}"
    
    def __add__(self,other):
        sum = 0
        for i in other:
            sum = sum + i.age
        return f"tum dono kuta sher ak hi hoti {self.age + sum}"
    

obj = animal("kuta", 14)
obj2 = animal("sher", 11)
obj3 = animal("makad",16)
print(obj + (obj2,obj3))
'''
#decorator
'''''
class animal:
    @property
    def show(self):
        print("kesa hey re tu")
    
obj = animal()

obj.show





def decorate(func):
    def wrapper():
        print("i will print my self before the fuc")
        func()
        print("i will print after the func")
    return wrapper


@decorate
def hello():
    print("hello i am ranga")


hello()


def decorate(func):
    def wrapper(a,b):
        print(" your addition is")
        func(a,b)
        print("i will print after the func")
    return wrapper


@decorate
def addition(a,b):
    print(f"your total is {a+b}")



addition(12,76)

'''

# args kwargs
'''''

def addition(*args):
    sum = 0 
    for i in args:
        sum = sum + i
    print(sum)

addition(12,213,435,53)

def info(**kwargs):
    print("your info\n\n")
    for i in kwargs:
        print(f"{i} :{ kwargs[i]}")
        
        
info(name = "ranga", age = 333 , design =" chuchaa")

def decorate(func):
    def wrapper(*args,**kwargs):
        print(" your addition is")
        func(*args,**kwargs)
        print("i will print after the func")
    return wrapper


@decorate
def addition(a,b):
    print(f"your total is {a+b}")



addition(12,76)
'''


# comphrehension (list , dic ,set)
'''''
l = []
for i in range(1,21):
    if i % 2==0:
        l.append(i)
print()


l = [i for i in range(1,21) if i % 2==0]

l = {i : i**2 for i in range (1,10)}

print(l)

l = {x*x for x in range(10) if x % 2 == 0}

'''

# lamda function
'''''

addition = lambda a,b : a+b

print(addition(12,13))



addition = lambda a: "even" if a %2 == 0 else "odd"
print(addition(12))
'''

# map filter and zip
'''''
a = [1,2,3,4,5]

result = map(lambda x : x*2,a)
print(list(result))


a = [1,2,3,4,5]

def double(x):
    return x*2
result = map(double,a)

print(list(result)
'''

'''''
def even (x):
     if x %2 == 0:
         return True
     else:
         return False
     
     a = [1,2,3,4,5]
     
     result = filter(even , a)
     print(list(result))


a = [1,2,3,4,5]

result = filter(lambda x : True if x%2 ==0 else False , a)

print(list(result))
'''







