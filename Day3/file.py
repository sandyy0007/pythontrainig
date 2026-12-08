import os
#read
def read():
    f = open("arya.txt", "r")   
    print(f.read())
    f.close()

#write
def write():
   f = open("arya.txt", "w")
   f.write("Welcome to Arya College of Engineering.\n")
   f.write("My name is Sandeep.\n")
   f.write("I am learning Python File Handling.\n")
   f.close()


def lines():
    f = open("arya.txt", "r")
    print(f.readlines())
    f.close()

def firstlineread():
    f = open("arya.txt", "r")
    print("\nReading first line:")
    print(f.readline())
    f.close()
    
def alllinesread():
   f = open("arya.txt", "r")
   print("\nReading all lines:")
   print(f.readlines())
   f.close()
   
def append():
    f = open("arya.txt", "a")
    f.write("This line is added using append mode.\n")
    f.close()
    print("\nData appended successfully!")

def update():
    f = open("arya.txt", "r+")
    print("\nReading using r+:")
    print(f.read())

    f.write("Updated content using r+ mode.\n")
    f.close()
    
def wr():
    f = open("new.txt", "w+")
    f.write("Python is a programming language.")

    f.seek(0)
    print("\nReading using w+:")
    print(f.read())
    f.close()
    
def ar():
    f = open("new.txt", "a+")
    f.write("\nPython supports file handling.")

    f.seek(0)
    print("\nReading using a+:")
    print(f.read())
    f.close()
    

def binary_read():  
    f = open("arya.txt", "rb")
    print("\nReading in binary mode:")
    print(f.read())
    f.close()


def binary_write():
   f = open("binary.dat", "wb")
   data = b"Hello Python Binary File"
   f.write(data)
   f.close()
   print("\nBinary file written successfully!")


f = open("arya.txt", "r")

print("\nCurrent file position:")
print(f.tell())

f.read(10)

print("Position after reading 10 characters:")
print(f.tell())

f.close()




f = open("arya.txt", "r")

f.seek(0)
print("\nReading after seek:")
print(f.read(10))

f.close()


