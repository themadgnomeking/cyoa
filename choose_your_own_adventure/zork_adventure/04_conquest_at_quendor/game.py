import os
import time
import sys

import game_text

story_score = 0
game_speed = []

def game():
    fast = 0.01
    os.system('cls')
    delayPrint(game_text.introduction_book, fast)

    #game logic
    #set game speed
        #fast = 0.01
        #medium = 0.07
        #slow = 0.15
    # while True - game active
    # play introduction
    # play first scene
    # give option 'search straw' or 'smash the box open with one of the rocks'
    # if 'search straw
    #    delayPrint(game_text.straw_search, fast)
    


def delayPrint(someText, speed):
    for character in someText:
        sys.stdout.write(character)
        sys.stdout.flush()
        time.sleep(speed)




game()