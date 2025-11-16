ch=input("enter single charecter :")
if ch>='a' and ch<='z':
    print("lowercase letter")
elif ch>='A' and ch<='Z':
    print("uppercase letter")
elif ch in '''~@#$%^&*()-=+{}[]:;"',.?/`''':
    print("special charecter")
elif ch in '''0123456789''':
    print("Digit")
