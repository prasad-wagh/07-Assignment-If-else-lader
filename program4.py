i=int(input("enter a annual income : "))
if i<=250000:
    print("No Tax")
elif i>=250001 and i<=500000:
    b=i-250000
    ans1=b/100*5
    print("Tax to be paid : ",ans1)
elif i>=500001 and i<=1000000:
    a=i-250000
    ans2=a/100*20
    print("Tax to be paid : ",ans2)
elif i>1000000:
    c=i-250000
    ans3=c/100*30
    print("Tax to be paid : ",ans3)
