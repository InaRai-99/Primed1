try:
    numbers = [9, 4, 1, 8, 6]
    max_num = numbers[0]
    for num in numbers:
        if num > max_num:
            max_num = num
    else:
        print("Maximum number is:", max_num)
except Exception as e:
    print("Error:", e)