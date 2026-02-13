try:
    count = int(input("Enter countdown start: "))
    while count > 0:
        print(count)
        count -= 1
    else:
        print("Countdown finished.")
except ValueError:
    print("Invalid input.")