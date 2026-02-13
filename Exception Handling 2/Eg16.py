try:
    fruits = ["Orange", "Strawberry", "Melon", "Grapes"]
    for index, fruit in enumerate(fruits):
        print(f"{index}: {fruit}")
except Exception as e:
    print("Error:", e)