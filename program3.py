u=int(input("enter a unit : "))

if u<=100:
    print("Total Bill : ",u*5)
elif u>=101 and u<=200:
    print("Total Bill : ",u*7)
elif u>=201 and u<=300:
    print("Total Bill : ",u*10)
elif u>300:
    print("Total Bill : ",u*15)
