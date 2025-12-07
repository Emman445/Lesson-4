costprice = float(input("enter the cp: "))
sellingprice = float(input("enter th sp: "))

if(sellingprice>costprice):
    print("profit")
    pt = sellingprice-costprice
    print(pt)
else :
    print("loss")