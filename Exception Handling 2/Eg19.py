try:
    for i in range(20):
        if i == 5:
            print("Stopping at 15")
            break
        print(i)
except Exception as e:
    print("Error:", e)