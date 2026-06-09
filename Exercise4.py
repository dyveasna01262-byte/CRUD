try:
    age=int(input(" Enter your age :"))
    if age<=12:
        print("==>your a child ")
    elif age<19:
        print("==>your a teen ")
    elif age<64:
        print("==>your a adult")
    elif age>=65:
        print("==>your a senior")
except:
    print("you can input only age")