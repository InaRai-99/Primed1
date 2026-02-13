person = {"name": "John"}
try:
    print(person["age"])
except KeyError:
    print("Key not found in dictionary.")