# functions
def isEven(n):    
    if(n%2==0):
        return "even"
    else:
        return "odd"
print(isEven(int(input("enter n:"))))

# Python supports default arguments natively
# Extend func(name)/greet(String) to accept an optional message
# parameter (use Java overloading; use Python default argument).

def func(name,age=20): # using default argument overloading is working
    return f"My name is {name}, {age} yrs old"


print(func("teja"))
print(func("sai bhagavan",21))

# List
ls=["a1","a2","a4",2,3,[1,2],3.43,(1,2,3)] # list can store different data types at the same time
i=0
while(i<len(ls)): # () are optional
    print(ls[i], type(ls[i]),end=" |") #a1 <class 'str'> |a2 <class 'str'> |a4 <class 'str'> |2 <class 'int'> |[1, 2] <class 'list'> |3.43 <class 'float'> |(1, 2, 3) <class 'tuple'> |
    i+=1
print()
ls.append("Hello i am added") #append at last
ls.remove(2) #Remove first occurrence of value and return nothing
print(ls.pop(3)) #Remove and return item at index (default last).
ls.insert(2,"a3")#add "a3" ele at index 2

#ls.sort()  # Raises TypeError ,Python doesn’t know how to compare an int with a str or float with str, etc
ls1=[1,2.33,4,3,1.2]

ls1.sort() #If all items are of the same or compatible types (like all numbers: int and float), it works
ls1.reverse() #Reverse IN PLACE.
i=0
while(i<len(ls1)): # () are optional
    print(ls1[i],end=" |") #a1 <class 'str'> |a2 <class 'str'> |a4 <class 'str'> |2 <class 'int'> |[1, 2] <class 'list'> |3.43 <class 'float'> |(1, 2, 3) <class 'tuple'> |
    i+=1

print()
# extend([ele1, ele2]) → Add multiple elements
# copy() → Clone the list without linking references
# clear() → Remove all elements
# len(lst) → Count elements
# max(lst), min(lst), sum(lst) → Numerical aggregates
# sorted(lst, reverse=True) → Returns a sorted copy (doesn’t modify original)
# List comprehension
sq=[x**2 for x in range(1,10)]  #generates sq numbers from 0 to 9
print(f"sq nums: {sq}")  #sq nums: [1, 4, 9, 16, 25, 36, 49, 64, 81]
odd=[x for x in range(10) if(x%2!=0)]
print(f"odd nums: {odd}") #odd nums: [1, 3, 5, 7, 9]

# Tuple - immutable
print(f"tuple ele in list = {ls[6][2]}") #accessing tuple element which is nested in list

a=(1,2,3.4,[2,3,"sai"],"teja")
print(a[3][2]) #accessing list element which is nested in tuple
t1=(1,)#creating single ele tuple
t1=t1+a # this is like reassigning data to variable not updating the data - so no error
print(t1) #(1, 1, 2, 3.4, [2, 3, 'sai'], 'teja')
print(a.count(2)) #Return number of occurrences of value.

print(a.index(2)) #Return first index of value.
# len(), max(), min() also work for tuple
# Membership test → if ele in tup:
print(3.4 in a) #True

#Dictionaries
dict={
    "name":"teja",
    "age":21
}
print(dict["name"]) #teja

dict["name"]="sai" #mutable
print(dict["name"]) #sai
#accessing
print(f"Age: {dict.get('age')}") #Age: 21 same like dict["name"]
#updating
dict.update({"name":"sai bhagavan","college":"KL","CGPA":10})
print(f"updated dict: {dict}") #updated dict: {'name': 'sai bhagavan', 'age': 21, 'college': 'KL', 'CGPA': 10}

print(dict.keys())
print(dict.values())
print(dict.items())
# print(dict.pop("age"))
for k,v in dict.items():
    print(f"{k}:{v}",end=", ")
print()

# pop(key) → removes and returns a value
# popitem() → removes last inserted pair (Python 3.7+)
# clear() → removes all items
# copy() → shallow copy
# setdefault(key, default) → adds a key if missing
# fromkeys(keys_list, value) → create dict from keys


#set - mutable , store various data types , unique ele
st=set() #empty set
sentence = "machine learning makes machines learn machine intelligence"
unique_words = set(sentence.split())
print(unique_words)
sett={1,2,3,"sai"}
print(sett) #{'sai', 1, 2, 3} #Elements are stored based on their hash values. diff order sometimes

sett.add(7.08) # add
print(sett) #{1, 2, 3, 'sai', 7.08}
sett.remove(3)
print(sett)
sett.discard(3)
print(sett) #checks and then delete

print("sai" in sett) #true
a = {"apple", "banana"} # already a used for tuple above still we can replace the data , but in update the tuple elements(up,de)
b = {"banana", "cherry"}

print(a | b)  # Union → {'apple', 'banana', 'cherry'}  ==set1.union(set2)
print(a & b)  # Intersection → {'banana'} ==set1.intersection(set2)
print(a - b)  # Difference → {'apple'} ==set1.difference(set2)

# a.clear() #remove all ele from set

# sorted() #The built-in sorted() function in Python works with any iterable data structure —
# but only if the elements are comparable - returns list for all(list,tuple,dict(based on keys return keys))
print(f"ls1: {sorted(ls1)}")
# print(f"t:{sorted(t1)}") #err
print(f"set a: {sorted(a)}")
print(f"dict sorting : {sorted(dict)}") #dict: ['CGPA', 'age', 'college', 'name'] - Python’s sorted() function sorts strings in lexicographical (dictionary) order — based on Unicode/ASCII values
print(f"dict case-insensitive sorting: {sorted(dict, key=str.lower)}") #['age', 'CGPA', 'college', 'name']

