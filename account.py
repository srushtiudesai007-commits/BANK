name=input("customer name:")
balance=float(input("intinal balance: "))

deposit=float(input("Deposit amount: "))
balance = balance + deposit

withdraw=float(input("withdraw amount: "))
balance = balance + deposit - withdraw

print("Costomer : ",name)
print("Updataed balance: Rs.",balance)
