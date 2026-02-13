try:
    num = int(input("Enter an interger:"))
    if num % 2 ==0:
        print("The number is even.")
    else:
        print ("The number is odd.")
except ValueError:
    print("Invalid input. Please enter an integer.")