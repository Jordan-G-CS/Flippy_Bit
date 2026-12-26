# code for flippy bit game

import random

characters = [
    '0', '1', '2', '3', '4', '5', '6', '7', '8', '9',
    'A', 'B', 'C', 'D', 'E', 'F'
]

while True:
    F = random.choice(characters)
    L = random.choice(characters)

    print(F+L)
    ans = hex(int(F+L, 16))
    # print(ans)

    user = input("Binary: ")

    user = hex(int(user, 2))

    if ans == user:
        print("correct!")
    else:
        break
        





# x = '00000101'
# print(hex(int(x, 2)))

# input = hex(int(x, 2))



# print(hex(int("05", 16)))

# ans = hex(int("05", 16))

# if input == ans:
# 	print("worked")



# y = 0x5

# print(hex(y))

# if hex(int(x, 2)) == hex(y):
# 	print("worked")


