try:
    numbers = [6, 7, 8, 9]
    squares = [x**2 for x in numbers]
    print("Squares:", squares)
except Exception as e:
    print("Error:", e)