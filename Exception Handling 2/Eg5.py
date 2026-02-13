try:
    my_tuple = (70, 80, 90)
    for i in range(len(my_tuple)):
        print(f"Element {i}: {my_tuple[i]}")
except Exception as e:
    print("Error:", e)