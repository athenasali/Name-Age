name = input("please enter your name:")
while True:
    try:
        age = int(input("enter your age:"))
        print("Name : ",name," and age is ",age)
        break
    except ValueError :
        print("enter a number")