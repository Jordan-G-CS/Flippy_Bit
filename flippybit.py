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
        self.t = False
        self.time_limit = 8

    def play(self):
        self.p = True

        while self.p:

            self.t = False

            while True:

                ans, user, total = self.game_loop()

                end_game = self.ending_checks(ans, user, total)

                if end_game:
                    break

            if not self.t:
                print("wrong!")

            inp = input("Do you wish to play again? (y/n): ")

            if inp != "y": 
                self.p = False


    def game_loop(self):
        F = random.choice(self.characters)
        L = random.choice(self.characters)

        print(F+L)
        ans = hex(int(F+L, 16))

        start = time.time()
        user = input("Binary: ")
        end = time.time()

        total = end-start

        user = hex(int(user, 2))

        return ans, user, total


    def ending_checks(self, ans, user, total):
        if ans != user:
            return True
        elif total > self.time_limit:
            print("took tooo long!")
            self.t = True
            return True
        else:
            return False






