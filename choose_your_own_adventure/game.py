import os
import time
import sys

from books.zork_adventure.book_04_conquest_at_quendor import game_text

story_score = 0
game_speed = []

def game():
    fast = 0.001
    os.system('cls')
    delayPrint(game_text.introduction_book, fast)
    delayPrint(game_text.first_scene, fast)
    choice = str(input("1: Search in the [straw]? 2: Smash the box open with one of the [rocks]?"))

    if choice == "1" or "straw":
        delayPrint(game_text.straw_search, fast)
    if choice == "2" or "rocks":
        delayPrint(game_text.open_box_with_rock, fast)


def menu():
    pass

def book_select():
    pass

    #game logic
    #set game speed
        #fast = 0.01
        #medium = 0.07
        #slow = 0.15
    # while True - game active
    # play introduction
    # play first scene
    # give option 'search straw' or 'smash the box open with one of the rocks'
    # if 'search straw'
    # if 'smash the box'
    
def gameover():
    
    pass

def delayPrint(someText, speed):
    for character in someText:
        sys.stdout.write(character)
        sys.stdout.flush()
        time.sleep(speed)




game()