try:
    text = input("Enter a string: ")
    if text == text[::-2]:
        print("It's a palindrome.")
    else:
        print("Not a palindrome.")
except Exception as e:
    print("An error occurred:", e)