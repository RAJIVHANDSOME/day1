# https://chatgpt.com/c/681b5fb9-59bc-8013-8603-eac5eccc3bc5 - entire chat
# https://chatgpt.com/s/dr_681b6e5899288191918ec2ad87a73b7c - basics
# int, float, bool, and str
age = 20           # integer
pi = 3.14          # float
flag = True        # boolean (capitalized True/False)
name = "Alice"     # string


print(type(age),type(pi),type(flag),type(name)) #<class 'int'> <class 'float'> <class 'bool'> <class 'str'>
op="add"
a=float(input(f"enter a for {op}")) #enter a for add
b=int(input("enter b:"))
print(type(a+b),a+b) #<class 'float'> 46.0
print(f"a: {a}") #a: 2.0
# In Java, 5/2 with integers yields 2 (integer division)
# In Python 3, 5/2 yields 2.5 (true division)
#Python also has floor division // (e.g. 5//2 is 2).
# Exponentiation is ** in Python (2**3 == 8), whereas Java uses Math.pow(2,3).
# Python does not have the ++ or -- operators that Java has; you increment with i += 1 instead.

# and, or, not, whereas Java uses &&, ||, !
print(f"a:{a},b:{b},then a==b :",a==b) # a:1.0,b:1,then a==b : True

if(a>b):
    print(f'{a}>{b}')
elif (a<b):
    print(f'{a}<{b}')
else:
    print(f'{a}=={b}') #1.0==1

i=0
while(i<3):     # parentheses are allowed, but optional
    print(i)
    i+=1

i=0
for i in range(1,6): # 1,2,3,4,5
    print(i,end="")
    if(i<5):
        print('|',end="") #1|2|3|4|5
    i+=1





