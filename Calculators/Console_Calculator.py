#calc
import time
import math

addition = ["+","Add","add","Addition","substraction"]
substraction = ["-","Sub","sub","Substraction","substraction"]
multiply = ["*","Product","product","multiply","Multiply"]
divide = ["/","divide","Divide","Quotient","quotient"]
power = ["**","power","Power"]

print("Welcome to 'Simply_Calculator', Loading...")
time.sleep(1)
print("-"*50)
print("Enter your operation and input Values to operate on.")
print("Operations Supported : 5")
print("-"*50)
time.sleep(1)

def operate(operator, args):
    if operator == "+":
        result = math.fsum(args)
    elif operator == "-":
        result = args[0]
        for a in args[1:]:
            result -= a
    elif operator == "*":
        result = math.prod(args)
    elif operator == "/":
        if len(args) == 2:
            result = args[0]/args[1]
        else:
            print("Division only takes two numbers, Please Re-Check!\nRecieved Numbers: ", args)
            result = None
    elif operator == "**":
        if len(args) == 2:
            result = math.pow(args[0],args[1])
        else:
            print("Power only takes two numbers, Please Re-Check!\nRecieved Numbers: ", args)
            result = None
    else: print("Operation Invalid or Not Supported yet!\nProvided Operator : ", operator)

    return result

def main():
    arguments = eval(input("Enter your Numbers(Seperated by Commas) : "))
    operation = input("What would you like to perform? : ")
    if operation in addition:
        print(operate("+", arguments))
    elif operation in substraction:
        print(operate("-",arguments))
    elif operation in multiply:
        print(operate("*",arguments))
    elif operation in divide:
        print(operate("/",arguments))
    elif operation in power:
        print(operate("**",arguments))
    else:
        print("Operation Invalid or Not Supported yet!\nProvided Operator : ", operation)

repeat = True
while repeat:
    main()
    ask = input("Would you like to re-Run :")
    if ask.lower() == "yes":
        pass
    else:
        print("Accepted 'No', Closing application")
        time.sleep(1)
        repeat = False
        print("-"*50)
    
