def convert():
    fInput = input("Enter your currency: ").lower()
    amount = int(input("Enter your amount: "))
    naira = round(amount / 1580, 2)
    usd = round(amount * 1580, 2)
    if fInput == "usd":
       print(usd)
    elif fInput == "naira":
       print(naira)
    else:
       print('Your Currency is not supported')
convert()