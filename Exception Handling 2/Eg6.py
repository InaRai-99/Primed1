try:
    student = {"name": "Charles", "age": 26}
    print("Name:", student["name"])
    print("Age:", student["age"])
except KeyError as e:
    print("Missing key:", e)