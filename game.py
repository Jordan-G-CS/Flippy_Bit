# call the flippybit class
# this is for abstraction

from flippybit import Flippy_Bit

g = Flippy_Bit()



print("Flippy bit game")

inp = input("Do you wish to play? (y/n): ")

if inp == "y":
    g.play()

print("game ended!")