def greet():
    mess = "Hello, welcome Sandeep!"
    print(mess)
#greet()
c=0
def add():
    global c   #UnboundLocalError: cannot access local variable 'c' where it is not associated with a value
    c+=1
#add()
#add()
#print(c)

p=0
def add1(s):
    global p
    p+=s
    print(p)
#add1(10)
#add1(5)
#print(p)

def outer():
    x="Hello"
    def inner():
      
        print(x)
    inner()
    print(x)
outer()