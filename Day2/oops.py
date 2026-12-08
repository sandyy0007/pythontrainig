from abc import ABC, abstractmethod

# ==========================================
# 1. CLASS AND OBJECT + CONSTRUCTOR
# ==========================================

class Human:

    species = "Human"  # Class Variable

    def __init__(self, name, age, gender, height, weight=0):
        self.name = name
        self.age = age
        self.gender = gender
        self.height = height
        self.weight = weight

    # Instance Method
    def description(self):
        print(self.name, self.age, self.gender,
              self.height, self.weight)

    # Class Method
    @classmethod
    def show_species(cls):
        print("Species:", cls.species)

    # Static Method
    @staticmethod
    def is_adult(age):
        return age >= 18


human1 = Human("Sandeep", 22, "Male", 5.8, 87)
human2 = Human("Ramesh", 30, "Male", 5.9, 75)

human1.description()
Human.show_species()
print("Adult:", Human.is_adult(22))


# ==========================================
# 2. ENCAPSULATION
# ==========================================

class BankAccount:

    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance  # Private Variable

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Insufficient balance")

    def get_balance(self):
        return self.__balance


account = BankAccount("Sandeep", 10000)

account.deposit(5000)
account.withdraw(2000)

print("Balance:", account.get_balance())


# ==========================================
# 3. INHERITANCE
# ==========================================

class Animal:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def description(self):
        print("Name:", self.name)
        print("Age:", self.age)


# Hierarchical Inheritance

class Flyer(Animal):

    def fly(self):
        print(self.name, "can fly")


class Swimmer(Animal):

    def swim(self):
        print(self.name, "can swim")


bird = Flyer("Parrot", 2)
fish = Swimmer("Goldfish", 1)

bird.description()
bird.fly()

fish.description()
fish.swim()


# ==========================================
# 4. MULTILEVEL INHERITANCE
# ==========================================

class LivingBeing:

    def breathe(self):
        print("Can breathe")


class Mammal(LivingBeing):

    def walk(self):
        print("Can walk")


class Dog(Mammal):

    def bark(self):
        print("Dog can bark")


dog = Dog()

dog.breathe()
dog.walk()
dog.bark()


# ==========================================
# 5. MULTIPLE INHERITANCE
# ==========================================

class Camera:

    def click_photo(self):
        print("Taking photo")


class Phone:

    def make_call(self):
        print("Making call")


class Smartphone(Camera, Phone):

    def use_internet(self):
        print("Using internet")


mobile = Smartphone()

mobile.click_photo()
mobile.make_call()
mobile.use_internet()


# ==========================================
# 6. SUPER() AND METHOD OVERRIDING
# ==========================================

class Parent:

    def show(self):
        print("Parent class method")


class Child(Parent):

    def show(self):
        super().show()
        print("Child class method")


obj = Child()
obj.show()


# ==========================================
# 7. POLYMORPHISM
# ==========================================

class Dog:

    def sound(self):
        print("Dog barks")


class Cat:

    def sound(self):
        print("Cat meows")


class Cow:

    def sound(self):
        print("Cow moos")


animals = [Dog(), Cat(), Cow()]

for animal in animals:
    animal.sound()


# ==========================================
# 8. ABSTRACTION
# ==========================================

class Vehicle(ABC):

    @abstractmethod
    def start(self):
        pass

    @abstractmethod
    def stop(self):
        pass


class Car(Vehicle):

    def start(self):
        print("Car started")

    def stop(self):
        print("Car stopped")


car = Car()

car.start()
car.stop()


# ==========================================
# 9. GETTERS AND SETTERS
# ==========================================

class Student:

    def __init__(self, name, marks):
        self.name = name
        self.__marks = marks

    @property
    def marks(self):
        return self.__marks

    @marks.setter
    def marks(self, value):
        if 0 <= value <= 100:
            self.__marks = value
        else:
            print("Invalid marks")


student = Student("Sandeep", 90)

print("Marks:", student.marks)

student.marks = 95

print("Updated Marks:", student.marks)


# ==========================================
# 10. MAGIC METHODS
# ==========================================

class Book:

    def __init__(self, title, pages):
        self.title = title
        self.pages = pages

    def __str__(self):
        return self.title

    def __len__(self):
        return self.pages


book = Book("Python OOP", 250)

print(book)
print("Pages:", len(book))


# ==========================================
# 11. HASATTR, GETATTR, SETATTR
# ==========================================

class Employee:

    def __init__(self, name):
        self.name = name


emp = Employee("Sandeep")

print(hasattr(emp, "name"))
print(getattr(emp, "name"))

setattr(emp, "salary", 50000)

print(emp.salary)




def pro(a,b,c):
    d=a*b*c
    print(d) 
    
def pro(a,b):
   c= a*b
   print(c)
pro(2,5)