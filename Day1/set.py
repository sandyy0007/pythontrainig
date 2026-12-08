companies= { 'apple', 'microsoft', 'google', 'amazon', 'facebook' }
com = {}
print(type(com))
prices= {65, 75, 85, 95, 105}
print(len(prices))
pr= {66, 76, 86, 96, 106,55,66,76, 86,96,106}
print(len(pr))
min_price = min(pr)
max_price = max(pr) 

prices.remove(75)
prices.discard(88)
print(prices)
print(prices.union(pr))
print(prices.intersection(pr)) 