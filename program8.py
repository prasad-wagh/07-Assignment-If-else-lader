num=int(input("enter a number : "))
if num==0:
    print("zero")
elif num%2==0:
    print("positive even")
elif num%2==1:
    print("positive odd")
elif num%2==0 and num<0:
    print("negative even ")
elif numi%2==1 and num<0:
    print("negative odd")
