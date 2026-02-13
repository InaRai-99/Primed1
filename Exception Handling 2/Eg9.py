try:
    items = ["Strawberry", "Orange", "Mango", "Grapes"]
    search = input("Enter item to search: ")
    for item in items:
        if item == search:
            print("Item found.")
            break
    else:
        print("Item not found.")
except Exception as e:
    print("Error:", e)