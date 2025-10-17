a = int(input("enter unit consumed: "))
if a<100:
    print("the total electricity bill is :",a*5)
elif a<=200:
    print("the total electricity bill is :",a*7)
else:
    print("the total electricity bill is :",a*10)