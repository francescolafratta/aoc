import os
import sys

target_dir = os.path.abspath("../../")
sys.path.insert(0, target_dir)
import input

if not (os.path.exists("input.txt")):
    input.save_input(year=2025, day=1)

class Dial:
    def __init__(self, position, lower, upper, counter):
        self.position = position
        self.lower = lower
        self.upper = upper
        self.counter = counter
    
    def moveRight(self, move):

        if ((self.upper - self.position) + 1) % move== 0:
            self.counter += 1



    def moveLeft(self, move):
        newPos = self.position - move
        modulo = newPos % self.upper
        self.position = modulo


        

myDial = Dial(50,0, 99, 0)
with open("input.txt", "r") as file:
    for line in file:
        direction = line[0]
        quantity = line[1:]
        if direction == 'L':
            myDial.moveLeft(int(quantity))
        if direction == 'R':
            myDial.moveRight(int(quantity))

print(myDial.counter)

newDial = Dial(50, 0, 99, 0)

assert newDial.moveLeft(move = 68) == 82
assert newDial.moveLeft(move = 30) == 52
assert newDial.moveRight(move = 48) == 0
assert newDial.moveLeft(move = 5) == 95
assert newDial.moveRight(move = 60) == 55
assert newDial.moveLeft(move = 55) == 0
assert newDial.moveLeft(move = 1) == 99
assert newDial.moveLeft(move = 99) == 0
assert newDial.moveRight(move = 14) == 14
assert newDial.moveLeft(move = 82) == 32

print (newDial.moveRight(-2))