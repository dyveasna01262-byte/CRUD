import random

number=random.randint(1,20);
life=5;
print("====Welcom to the Number guess Game====")

while True:
    try:
        guess=int(input("Guess the number (1-20) : "));
    except:
        print("==>Invalid input , enter the number!!")
        continue
    if guess==number:
        print(f"Congratulation ! You geussed the Number {number}");
        break
    else:
        life-=1;
        print("==>Try agin ");
        if guess<number:
            print(f"==>Too low ! Your life {life}")
        else:
            print(f"==>Too hight ! Your life {life}")