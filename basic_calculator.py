def add(x,y):
    return x+y
def subtrack(x,y):
    return x-y
def multiply(x,y):
    return x*y
def devide(x,y):
    if y == 0:
        return "not devide 0"
    return x/y

def show_menu():
    print ("*"* 20)
    print("BASIC CALCULATOR")
    print("*"* 20)
    print("Press 1: Add")
    print("Press 2: Subtract")
    print("Press 3: Multiply")
    print("Press 4: Division")
    print("Press 5: exit")

while True:
    show_menu()
    choice = input("Enter your number [1-5]-->")

    if choice == "5":
        print ("thank you")
        break

    if choice not in ["1","2","3","4"]:
        print("Invalid input","please choss the curret option 1-5 ")
        continue

    try:
        number01=float(input("Enter your first number :"))
        number02=float(input("Enter your second number :"))
    except:
        print("--just number allow--")
        continue
    if choice == '1':
        print(f"Result :-  {number01} + {number02} = {add(number01,number02)}") 
    elif choice == '2':
        print(f"Result :-  {number01} - {number02} = {subtrack(number01,number02)}") 
    elif choice == '3':
        print(f"Result :-  {number01} * {number02} = {multiply(number01,number02)}") 
    elif choice == '4':
        print(f"Result :-  {number01} / {number02} = {devide(number01,number02)}") 



  