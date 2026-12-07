# ==========================================
# PYTHON: NAMESPACE AND SCOPE
# ==========================================


# 1. LOCAL SCOPE
# Variable declared inside a function

def greet():
    mess = "Hello, welcome Sandeep!"
    print(mess)

# greet()


# ==========================================
# 2. GLOBAL SCOPE
# ==========================================

# Example 1: Modifying global variable

c = 0

def add():
    global c
    c += 1

# add()
# add()
# print(c)


# Example 2: Global variable with arguments

p = 0

def add1(s):
    global p
    p += s
    print(p)

# add1(10)
# add1(5)
# print(p)


# ==========================================
# 3. ENCLOSING SCOPE (nonlocal)
# ==========================================

def outer():
    x = 0

    def inner():
        nonlocal x
        x += 1
        print("inner:", x)

    inner()
    inner()

    print("outer:", x)

# outer()


# ==========================================
# 4. LEGB RULE
# Local -> Enclosing -> Global -> Built-in
# ==========================================

x = "Global"

def outer1():
    x = "Enclosing"

    def inner1():
        x = "Local"
        print(x)

    inner1()
    print(x)

# outer1()
# print(x)


# ==========================================
# 5. BUILT-IN SCOPE
# ==========================================

print(len("global"))


# ==========================================
# 6. GLOBAL KEYWORD
# ==========================================

a = 10

def f2():
    global a
    print(a)

f2()


# ==========================================
# 7. RETURNING LOCAL VARIABLE
# ==========================================

def f1():
    y = 5
    return y

x = f1()
print(x)


# ==========================================
# 8. PRACTICE 1: LOCAL VS GLOBAL
# ==========================================

a = 5

def f3():
    a = 10
    print("Local a:", a)

f3()
print("Global a:", a)


# ==========================================
# 9. PRACTICE 2: MODIFY GLOBAL VARIABLE
# ==========================================

t = 5

def f4(s):
    global t
    t = t + s

f4(10)
print("Global t:", t)


# ==========================================
# 10. PRACTICE 3: NONLOCAL KEYWORD
# ==========================================

def f5():
    n = 1

    def inner():
        nonlocal n
        n += 3

    inner()
    inner()

    return n

print("Final n:", f5())


# ==========================================
# 11. GLOBAL VARIABLE INCREMENT
# ==========================================

n = 1

def f():
    global n
    n += 1

f()
print("Updated n:", n)


# ==========================================
# END OF PROGRAM
# ==========================================
