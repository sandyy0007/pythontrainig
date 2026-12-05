student = {
    "name": "Sandeep",
    "age": 22,
    "branch": "CSE"
}
print("My name is " + student["name"] +
      " and my age is " + str(student["age"]) +
      " and my branch is " + student["branch"])
i = 10
i += 1
print(i) 
i = 10
j=5
i+=j
print(i)
i = 10
j=5
i-=j
print(i)
i = 10
j=5
i*=j
print(i)
i = 14
j=5
i/=j   
print(i)
i = 10
j=5 
i**=j
print(i)
i = 14
j=5
i//=j
print(i)

   
stock_prices = {
    'company': 'tcs',
    'prize': 237,
    'ebdta': 5555,
    'putoption': 'buy'
}

print(stock_prices)
print(stock_prices.items())
print(stock_prices.values())
print(stock_prices.keys())


li=list(stock_prices.values())
li1=list(stock_prices.keys())
li2= list(stock_prices.items())
print(li)
print(li1)
print(li2)
type(li)
stock_prices.clear()
print(stock_prices)



data = input("Enter a string: ")
words = data.split()
print("Total number of words in the string: ", len(words))
for i in words:
    print(i, "=", words.count(i))