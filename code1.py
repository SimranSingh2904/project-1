p=int(input("enter num:"))
c=int(input("enter marks:"))
m=int(input("enter marks:"))
a=((p+c+m)/300*100)
if a>=90:
    print("A+")
elif a>=80:
    print("A")
elif a>=70:
    print("B")
elif a>=60:
    print("C")
else:
    print("fail")