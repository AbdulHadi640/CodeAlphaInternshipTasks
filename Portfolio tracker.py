stocks={
    "BTC":60000,
    "DOGE":1.0,
    "SUI":2.0,
    "APl":400,
    "TSLA":190
}

while True:
    user_stock_name=input("Enter Your Stock Name: ").upper()
    if user_stock_name.isalpha():
        pass
    else:
        print("You enter Wrong Name")

    user_stock_quantity=int(input("Enter Stock Quantity: "))

    stock_value=stocks[user_stock_name]
    total_investment=stock_value*user_stock_quantity


    with open("investment.txt", "a") as file:
        file.write(f"{user_stock_name}={total_investment}\n")
    is_continue=input("Do you want to Continue to Calculate 'yes' or 'no':")
    if is_continue=="no":
        break
