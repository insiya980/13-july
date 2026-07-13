costPrice=int(input("Enter the cost price:"))
sellingPrice=int(input("Enter the selling price:"))
if(sellingPrice > costPrice):
    amount=sellingPrice-costPrice
    print("Profit amount",amount)

else:
    print("No Profit ")