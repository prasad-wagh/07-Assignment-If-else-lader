a=int(input("enter first angel : "))
b=int(input("enter second angel : "))
c=int(input("enter third angel : "))

if a<90 and b<90 and c<90:
    
    if a+b+c==180:
        print("trangel is acute")
else:
    print("trangel is not acute")
