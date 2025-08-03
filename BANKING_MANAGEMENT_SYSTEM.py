balance = 0
def deposit_money():
    global balance
    try:
        dep = float(input("give the amount to deposit : "))
        if dep < 0:
            print("invalide amount")
        else:
            balance += dep
            print (f"{dep}$ deposited successfully")
    except ValueError:
        print("invalide value , please enter a number")   
def withdraw_money():
    global balance
    try:
        withd = float(input("put the amount to withdraw : "))
        if withd > balance:
            print("the amount that you puted is more than your balance")
        else:
            balance -= withd
            print(f"{withd}$ withdrawed successfully")
    except ValueError:
        print("invalide value, please enter a number")   
def show_balance():
    print(f"your balance is : ${balance:.2f}")
is_running = True
while is_running:
    print("====banking program====")
    print("1=>deposit money")
    print("2=>withdraw money")
    print("3=>show balance")
    print ("4=>exit")
    choice = input("enter your choice (1-4) : ")
    if choice == '1':
        deposit_money()
    elif choice == '2':
        withdraw_money()
    elif choice == '3':
        show_balance()
    elif choice == '4':
        is_running = False
    else:
        print("invalide choice")
        


     