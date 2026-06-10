
lowercase = "abcdefghijklmnopqrstuvwxyz"
uppercase = lowercase.upper()
symbols = "!#$%&()*+,-:;<=>?@[]^_{|}~ "
numbers = [i for i in range(10)]

password = input("Enter your password : ")\

if len(password) < 8:
    print("Password must be more 8 characters long.")


upper_saisfied = 0
lower_satisfied = 0
symbol_satisfied = 0
number_satisfied = 0

for char in password:
    if char.isupper():
        upper_saisfied += 1
    elif char.islower():
        lower_satisfied += 1
    elif char.isdigit():
        number_satisfied += 1
    elif char in symbols:
        symbol_satisfied +=1

    if upper_saisfied and lower_satisfied and symbol_satisfied  and number_satisfied:
        break

if upper_saisfied and lower_satisfied and symbol_satisfied  and number_satisfied:
    print("Password is strong")
else:
    print("password is weak")
