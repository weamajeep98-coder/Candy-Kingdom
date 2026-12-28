print(r'''
*******************************************************************************
                                               /\      /\
                                               ||______||
                                               || ^  ^ ||
                                               \| |  | |/
                                                |______|
              __                                |  __  |
             /  \       ________________________|_/  \_|__
            / ^^ \     /=========================/ ^^ \===|
           /  []  \   /=========================/  []  \==|
          /________\ /=========================/________\=|
       *  |        |/==========================|        |=|
      *** | ^^  ^^ |---------------------------| ^^  ^^ |--
     *****| []  [] |           _____           | []  [] | |
    *******        |          /_____\          |      * | |
   *********^^  ^^ |  ^^  ^^  |  |  |  ^^  ^^  |     ***| |
  ***********]  [] |  []  []  |  |  |  []  []  | ===***** |
 *************     |         @|__|__|@         |/ |*******|
***************   ***********--=====--**********| *********
***************___*********** |=====| **********|***********
 *************     ********* /=======\ ******** | *********
*******************************************************************************
''')
print("Welcome to The Candy Kingdom!.")
print("Your mission is to save Princess Bubblegum from the Ice King.")
#first we will choose the direction:
direction= input('You can go either "right" or "left" to find some help. '
                 'Which way will you choose? \n'). lower()
if direction == "right":
    donut_or_sword = input('You meet Jake the Dog, and he becomes your companion.'
                           ' Then you find yourself in front of a river, and the River Beast challenges you.'
                           'You have a "donut" and a "sword" in your bag. Which one will you choose? \n'). lower()
    if donut_or_sword == "donut":
        box_color = input('You won the beast\'s heart, and he lets you pass.'
                          'Finally, you are in the Ice Kingdom.'
                          'You see two boxes: a "red" one and a "blue" one. Which one will you choose?').lower()
        if box_color == "red":
            print("You find some balloons. "
                  "They help you reach the top of the Ice Palace, where you find the princess. "
                  "You fight the Ice King, and you win!")
        elif box_color == "blue":
            print("Oh no! The box exploded. You are dead.")
        else:
            print("you typed a wrong input.start over.")
    elif donut_or_sword == "sword":
        print("Oh no! The River Beast is stronger than you. You are dead.")
    else:
        print("you typed a wrong input.start over.")
else:
    print("The Fire Princess burned you. Game over.")
