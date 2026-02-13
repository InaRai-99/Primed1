try:
    for i in range(10, 50):
        if i % 5 == 0:
            continue
        print(i)
except Exception as e:
    print("Error:", e)