import re
pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
email = input("Enter your email address: ")
if re.match(pattern, email):
    print("Valid email address.")
else:
    print("Invalid email address.")
    
    
#lambda function to validate email address
validate_email = lambda email: re.match(pattern, email) is not None
print(validate_email(email))


#lambda function even odd
is_even = lambda x: x % 2 == 0
print(is_even(4))  # True

#sum is even or odd
sum_is_even = lambda a, b: (a + b) % 2 == 0
print(sum_is_even(3, 5))  # True

#lambda function to sum given n numbers
sum_n_numbers = lambda *args: sum(args)
print(sum_n_numbers(1, 2, 3, 4, 5))  # 15

#lambda function to find sum 1 to n
sum_1_to_n = lambda n: sum(range(1, n + 1))
print(sum_1_to_n(5))  # 15

