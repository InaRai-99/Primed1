try:
    f = open("nonexistent.txt", "r")
    print(f.read())
except FileNotFoundError:
    print("The file does not exist.")