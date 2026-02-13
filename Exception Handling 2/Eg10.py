try:
    age = int(input("Enter age: "))
    if age >= 18:
        citizen = input("Are you a citizen? (yes/no): ")
        if citizen.lower() == "yes":
            print("Eligible to vote.")
        else:
            print("Not eligible.")
    else:
        print("Too young to vote.")
except ValueError:
    print("Invalid age.")