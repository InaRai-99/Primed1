try:
    data = {"a": 1, "b": 2, "c": 3}
    for key, value in data.items():
        print(f"{key}: {value}")
except Exception as e:
    print("Error:", e)
