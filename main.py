# Python Banking Program

def show_balance(balance):
    print("*****************************************")
    print(f"    Your Balance is ${balance:.2f}      ")
    print("*****************************************")

def deposite():
    amount = float(input("Enter the amount you want to deposit: "))

    if amount < 0:
        print("*********************************************")
        print("     You cannot deposit negative amount.     ")
        print("*********************************************")
        return 0
    else:
        print("*************************************")
        print(f"    You deposited ${amount:.2f}     ")
        print("*************************************")
        return amount

def withdraw(balance):
    amount = float(input("Enter the amount you want to withdraw: "))

    if amount > balance:
        print("*****************************")
        print("     Insufficient funds.     ")
        print("*****************************")
        return 0
    elif amount < 0:
        print("*********************************************")
        print("     You cannot withdraw negative amount.    ")
        print("*********************************************")
        return 0
    else:
        print("*************************************")
        print(f"    You withdred ${amount:.2f}      ")
        print("*************************************")
        return amount


def main():
    balance = 0
    is_running = True

    while is_running:
        print("*************************")
        print("     Banking Program     ")
        print("*************************")
        print("1. Show Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")
        print("*************************")

        choice = int(input("Enter your choice ( 1 - 4 ): "))

        if choice == 1:
            show_balance(balance)
        elif choice == 2:
            balance += deposite()
        elif choice == 3:
            balance -= withdraw(balance)
        elif choice == 4:
            is_running = False
        else:
            print("*************************")
            print("     Invalid Choice      ")
            print("*************************")
    print("*********************************************")
    print("     Thank you for using Banking Program     ")
    print("*********************************************")

if __name__ == "__main__":
    main()