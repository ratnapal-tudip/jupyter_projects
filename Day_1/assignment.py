import json
import os
import random

db_file = "bank_db.json"




def read():
    # creating db if not exists
    if not os.path.exists(db_file):
        with open(db_file, "w") as fp:
            json.dump({}, fp, indent=4)

    with open(db_file, "r") as fp:
        return json.load(fp)


def write(data):
    with open(db_file, "w") as fp:
        json.dump(data, fp, indent=4)


def add_user(name, balance=0):
    data = read()

    # creating random account number
    account_no = random.randint(111111111111, 999999999999)
    data[account_no] = {
        "name": name,
        "balance": balance
    }

    write(data)


def get_user(account_no):
    data = read()
    return data.get(account_no)


def add_money(account_no, amount):
    data = read()

    if account_no not in data:
        print("account not found")

    data[account_no]["balance"] += amount
    write(data)

def withdraw_money(account_no, amount):
    data = read()

    if account_no not in data:
        print("account not found")

    existing_amount = data[account_no]["balance"]
    if amount > existing_amount:
        print("Balance is not enough bro!")

    else:
        data[account_no]["balance"] -= amount
        write(data)
        print("Money withdrawn succesfully")


while True:
    print("""
1) create bank account
2) show your account deatils
3) add money to your account
4) withdra money from your accont
5) exit
""")
    
    user_input = input("Enter your choice: ")
    if user_input == "1":
        name = input("Enter your name: ")
        add_user(name=name)
        print("Your account created successfully!")
    elif user_input == "2":
        name = input("Enter your name to see the details: ")
        data = read()

        # print(data)
        # print(type(data))
        flag = 0
        for acc, user in data.items():
            if user.get("name") == name:
                print(f"account number : {acc}\n{user}")
                flag +=1
                break
        if not flag:
            print("No user found with that name")
        # print(data)
    elif user_input == "3":
        account = input("Enter your account number :")
        amount = int(input("Enter amount to add : "))
        try:
            add_money(amount=amount, account_no=account)
            print("Added money to your account.")
        except KeyError:
            print("Account not found.")
    elif user_input == "4":
        account = input("Enter your account number :")
        amount = int(input("Enter amount to withdraw : "))
        try:
            withdraw_money(amount=amount, account_no=account)
            # print("money withdrawn from your account.")
        except KeyError:
            print("Account not found.")
    else:
        print("invalid choice")
        break
