MIN_BALANCE=2000

name=input("customer name:")
balance=float(input("intinal balance: "))

deposit=float(input("Deposit amount: "))
balance = balance + deposit

withdraw=float(input("withdraw amount: "))
if balance - withdraw < MIN_BALANCE:
    print("Withdraw denied : min balance required")
else:
    balance = balance + deposit - withdraw

print("Costomer : ",name)
print("Updataed balance: Rs.",balance)
