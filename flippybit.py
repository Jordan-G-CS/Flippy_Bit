# code for flippy bit game

import random
import time

class Flippy_Bit:

    # edit init for later when you want to change keys for 1's and 0's
    def __init__(self):
        self.characters = [
            '0', '1', '2', '3', '4', '5', '6', '7', '8', '9',
            'A', 'B', 'C', 'D', 'E', 'F'
        ]
        self.p = False
        self.time_limit = 8

    def play(self):
        self.p = True

        while self.p:

            t = False

            while True:
                t = False

                F = random.choice(self.characters)
                L = random.choice(self.characters)

                print(F+L)
                ans = hex(int(F+L, 16))

                start = time.time()
                user = input("Binary: ")
                end = time.time()

                total = end-start

                user = hex(int(user, 2))

                if ans != user:
                    break
                if total > self.time_limit:
                    print("took tooo long!")
                    t = True
                    break

            if not t:
                print("wrong!")

            inp = input("Do you wish to play again? (y/n): ")

            if inp != "y": 
                self.p = False



        






# print("Flippy bit game")

# inp = input("Do you wish to play? (y/n): ")
# play = False

# if inp == "y": 
#     play = True

# while play:

#     t = False

#     while True:
#         t = False

#         F = random.choice(characters)
#         L = random.choice(characters)

#         print(F+L)
#         ans = hex(int(F+L, 16))

#         start = time.time()
#         user = input("Binary: ")
#         end = time.time()

#         total = end-start

#         user = hex(int(user, 2))

#         if ans != user:
#             break
#         if total > 8:
#             print("took tooo long!")
#             t = True
#             break

#     if not t:
#         print("wrong!")

#     inp = input("Do you wish to play again? (y/n): ")
#     play = False

#     if inp == "y": 
#         play = True
    
        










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


