amt=int(input("enter a amount : "))
if amt<1000:
    print("no discount")
elif amt>=1000 and amt<=4999:
    print("discount applied  : 5%")
    ans1=amt/100*5
    print("final amount : ",amt-ans1)
elif amt>=5000 and amt<=9999:
    print("discount applied : 10%")
    ans2=amt/100*10
    print("final amount : ",amt-ans2)
elif amt>=10000 and amt<=19999:
    print("discount applied : 20%")
    ans3=amt/100*20
    print("final amount : ",amt-ans3)
elif amt>=20000:
    print("discount applied : 30%")
    ans4=amt/100*30
    print("final amount : ",amt-ans4)
