print("======Write your price of iteam======")
iteam1=float(input("Enter your iteam1 : "))
iteam2=float(input("Enter your iteam2 : "))
iteam3=float(input("Enter your iteam3 : "))
sum=iteam1+iteam2+iteam3;
tax=sum*(8/100)


print("====== your invoice of iteam======");
print(f" iteam1 : {iteam1} $");
print(f" iteam2 : {iteam2} $")
print(f" iteam3 : {iteam3} $")
print(f" Sum : {sum} $")
print(f" Tax : {tax} $")
if sum>=50 :
    print("==>Discount 10% ")
    total=sum-(sum*(10/100))-tax
else:
    total=sum-tax;
print(f" Total : {total} $")