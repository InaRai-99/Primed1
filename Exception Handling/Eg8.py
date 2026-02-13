try:
    file = open("example.txt", "r")
    print(file.read())
except FileNotFoundError:
    print("File not found.")
finally:
    print("Finished file access attempt.")