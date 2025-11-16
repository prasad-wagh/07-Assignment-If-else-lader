age=int(input("enter a age : "))
weight=int(input("enter a weight : "))
hb=float(input("enter a HB : "))
if ((age>18 and age<65) and (weight>50) and (hb>12.5)):
    print("eligible for blood donation")

else:
    print("Not eligible for blood donation")
