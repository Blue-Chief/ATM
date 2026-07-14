balance = 1500

def deposit_funds():
    deposit = float(input("Enter Amount to Deposit: "))
    
    if deposit < 0:
        print("Deposit must be a Positive Value")
        return
    
    global balance
    balance += deposit
    print(f"Deposit of {deposit} was successful")

def withdraw_funds():
    withdraw = float(input("Enter Amount to Withdraw: "))
    global balance

    if withdraw < 0:
        print("Withdrawal request must be positive value")
    elif withdraw > balance:
        print("Withdrawal must be below Account Balance")
        return
    
    balance -= withdraw
    print(f"Withdrawal of {withdraw}")


def check_balance():
    print(f"Current Account Balance is {balance}")

def transfer_funds():
    amount_to_transfer = float(input("Enter Amount to Transfer"))
    global balance

    if amount_to_transfer < 0:
        print("Transfer request must be positive value")
    elif amount_to_transfer > balance:
        print("Transfer must be below Account Balance")
        return
    
    account_to_transfer = input("Enter Account to Transfer to: ")

    if len(account_to_transfer) != 10:
        print("Account Number must be 10 digits")
        return
    
    balance -= amount_to_transfer
    print(f"Transfer of {amount_to_transfer} to Account Number {account_to_transfer} was successful")

def exit_program():
    exit()


while True:

    print(
        """
        1. Deposit
        2. Withdraw
        3. Check Balance
        4. Transfer
        5. Exit
        """
    )

    num = input()
    match num:
        case "1":
            deposit_funds()
        
        case "2":
            withdraw_funds()

        case "3":
            check_balance()

        case "4":
            transfer_funds()

        case "5":
            exit_program()
