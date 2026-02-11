# class Dog extends Animal {
#     Dog() {
#         super(); // calls Animal's constructor
#         System.out.println("Dog constructor");
#     }
#     void sound() {
#         super.sound(); // calls Animal's sound()
#         System.out.println("Dog barks");
#     }
# }
# https://chatgpt.com/canvas/shared/684eb07973648191b10a3da45c5c48f6 - java's inheritance & polymorphism

# public == name // no underscore req
# protected == _name
# private == __name
# def __init__(self, name):
#     self.__name = name  # private by convention, via name mangling
#     self._age = 30  # considered protected
#     self.country = "IN"  # public
class Person:
    def __init__(self,name,age):
        self.name=name # self is required
        self.age=age

    def greet(self):
        print(f"Konnichiwa , watashi wa {self.name} desu , {self.age} saii desu")
# this.name = name;  // this is optional unless names conflict
p1=Person("teja",22)
p1.greet()


class Animal:
    def __init__(self):
        print("Animal constructor")

    def sound(self):
        print("Animal sound")

class Dog(Animal):
    def __init__(self):
        super().__init__()  # calls Animal’s __init__
        print("Dog constructor")

    def sound(self):
        super().sound()  # calls Animal’s sound
        print("Dog barks")


