# names = []

# for _ in range(3):
#     names.append(input("what's your name: "))

# for name in sorted(names):
#     print(f"hello, {name}")

# name = input("What's your name? ")

# with open("names.txt", "a") as file:
#     file.write(f"{name}\n")

# file = open("names.txt", "a")
# file.write(f"{name}\n")
# file.close()

with open("names.txt", "r") as file:
    for line in file:
        print("hello,", line.rstrip())
#   lines = file.readlines()

# for line in lines:
#     print("Hello,", line)
