# | Feature                | Java                        | Python              |
# | ---------------------- | --------------------------- | ------------------- |
# | Single Inheritance     | ✅ Yes                       | ✅ Yes               |
# | Multiple Inheritance   | ❌ Only via interfaces       | ✅ Yes               |
# | Multilevel Inheritance | ✅ Yes                       | ✅ Yes               |
# | Hybrid Inheritance     | ❌ No                        | ✅ Yes               |
# | Method Overriding      | ✅ With `@Override`, `super` | ✅ With `super()`    |
# | Method Overloading     | ✅ Yes                       | ❌ Not directly      |
# | Duck Typing            | ❌ No                        | ✅ Yes               |
# | Static Typing          | ✅ Strongly Typed            | ❌ Dynamically Typed |

# 1. Single Inheritance
class Animal:
    def sound(self):
        print("Animal sound")

class Dog(Animal):
    def bark(self):
        print("Dog barks")

 # 2. Multilevel Inheritance
class Animal:
    def eat(self):
        print("Eating")


class Dog(Animal):
    def bark(self):
        print("Bark")


class Puppy(Dog):
    def weep(self):
        print("Weeping")

# 3. Multiple Inheritance - Java: # ❌ Not supported directly. Java uses interfaces instead:

# B. Method Overriding with super()
#  super.greet();  // call Parent's greet in java
# super().greet()  # call Parent's greet in python

# Duck Typing (Python):
# "If it behaves like a duck, it's treated like a duck" — type is determined by behavior, not by declaration.
#
# Static Typing (Java):
# Type of a variable is explicitly declared and checked at compile-time. ✅

# constructor call to a superclass
#  Parent(String message){} constructor of Parent cls
# super("fsdfa ");  // Call to superclass constructor in java

# def __init__(self, message):  constructor of Parent cls
# super().__init__("fsdfa ")  # Call to superclass constructor

# MRO (Method Resolution Order) is:
# The order in which Python looks for a method or attribute in a class hierarchy.
# C3 Linearization is:
# The algorithm Python uses to compute the MRO for new-style classes (i.e., classes that inherit from object).

class A: pass
class B(A): pass
class C(A): pass
class D(B, C): pass

print(D.__mro__) # (<class '__main__.D'>, <class '__main__.B'>, <class '__main__.C'>, <class '__main__.A'>, <class 'object'>)


# Parent has no-arg constructor, and Subclass has parameterized constructor
# Parent() {}
# public Child(String msg) {
#      // super(); // Automatically inserted by Java if not written
#     System.out.println("Child constructor: " + msg);
# }

# Parent has only parameterized constructor

# Parent(String msg) {}
# public Child(String msg) {
#         // ❌ Compilation error if we don’t explicitly call super(...)
#         super(msg); // ✅ Required because Parent has no no-arg constructor
#         System.out.println("Child constructor: " + msg);
# }
# If you skip the super().__init__(), the Parent constructor simply won’t run — Python doesn't insert anything automatically like Java.

