try:
    names = ["Clark", "Wayne"]
    scores = [70, 95]
    for name, score in zip(names, scores):
        print(f"{name}: {score}")
except Exception as e:
    print("Error:", e)