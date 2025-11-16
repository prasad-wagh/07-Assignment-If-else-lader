temp=int(input("enter temp :"))
if temp<0:
    print("freezing cold")
elif temp>=0 and temp<=10:
    print("very cold")
elif temp>=11 and temp<=20:
    print("cold")
elif temp>=21 and temp<=30:
    print("warm")
elif temp>=31 and temp<=40:
    print("hot")
elif temp>40:
    print("Extream heat")
