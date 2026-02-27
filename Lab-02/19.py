try:
    age = int(input("Enter your age: "))

    if age <= 18:
        raise ValueError("You cannot vote")

    print("You can vote")

except ValueError as e:
    print(e)
