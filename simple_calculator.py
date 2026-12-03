import os
def clear_screen():
    os.system("cls" if os.name=="nt" else "clear")
def show():
    print("This is simple calculator ")
    print("You Can Calculate (+,*,/,-")
    print("Choose your operator ")
def calcu(num1,num2,otp):
    if otp=="+":
        return num1+num2
    elif otp=="*":
        return num1*num2
    elif otp=="/":
        if num2==0:
            return "invallid input number cannot be divided by 0"
        return num1/num2
    elif otp=="-":
        return num1-num2
    else:
        return "invalid input"
while True:
    show()
    num1= float(input("Enter your Number : "))
    num2= float(input("Enter Your Number: "))
    otp= input("Enter your Operator: ")
    print("Result = ",calcu(num1,num2,otp))
    print("\n1.Continue")
    print("2.Clear screen & Continue")
    print("3. Exit")
    choice= input("Choose an option: ")
    if choice=="1":
        continue
    elif choice=="2":
        clear_screen()
    elif choice=="3":
        print("Goodbye !!! \n THANKS FOR USING")
        break
    