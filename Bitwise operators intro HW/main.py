num = int(input("Enter an integer :"))


if num & 1 == 0:
    print(f"{num} is even")
elif num & 1 == 1:
    print(f"{num} is odd")