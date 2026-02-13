try:
    x = int(input("Enter number: "))
    y = 10 / x
except ValueError:
    print("Not a number.")
except ZeroDivisionError:
    print("Cannot divide by zero.")