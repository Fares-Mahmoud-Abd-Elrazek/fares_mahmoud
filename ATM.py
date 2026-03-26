balance=1000

def check_balance():
    global balance
    print("your current balance is",balance)
    
def deposit():
    ammount= int(input("Enter your ammount:"))
    global balance
    if ammount >0:
        balance=ammount +balance
        
        print("you have deposited",ammount,".your new balance is",balance)
    else:
        print("Invalid deposit")
        
def withdraw():
    global balance
    print("choose your ammount:")
    print("1. 50")
    print("2. 100")
    print("3. 200")
    print("4. 300")
    ammount = int(input("choose your ammount:"))
    if ammount == 1:
        balance = balance - 50
        print("you withdraw",50,".your new balance is",balance)
    elif ammount ==2:
        balance = balance - 100
        print("you withdraw",100,".your new balance is",balance)
    elif ammount ==3:
        balance = balance - 200
        print("you withdraw",200,".your new balance is",balance)
    elif ammount == 4:
        balance = balance - 300
        print("you withdraw",300,".your new balance is",balance)
    else:
        print("Invalid withdraw")

def atm():
    while True:
        print("Welcome to the ATM services")
        print("1. check balance")
        print("2. deposit")
        print("3. withdraw")
        print("4. Exit")
        choice= int(input("Enter your choice:"))
        
        if choice ==1:
            check_balance()
            print("Do you want other service?")
            print("1. Yes")
            print("2. No")
            two_choice = input("choose?")
            if two_choice == "1":
                continue
            elif two_choice == "2":
                print("Thank you !")
                break
            else:
                print("Invalid Choice")
        elif choice ==2:
            deposit()
            print("Do you want other service?")
            print("1. Yes")
            print("2. No")
            two_choice = input("choose?")
            if two_choice == "1":
                continue
            elif two_choice == "2":
                print("thank you !")
                break
            else:
                print("Invalid Choice")
        elif choice ==3:
            withdraw()
            print("Do you want other service?")
            print("1. Yes")
            print("2. No")
            two_choice = input("choose?")
            if two_choice == "1":
                continue
            elif two_choice == "2":
                print("Thank you !")
                break
            else:
                print("Invalid Choice")
        elif choice ==4:
            print("Thank you !")
            break
        else:
            print("Invalid choice !")
        
atm()





