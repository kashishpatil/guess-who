# Name : Kashish Patil
# Date : 1/12/2022
# Description : The text-based version of the Guess Who game. This will act as
# a prototype for the final game, almost like a skeleton.

# make button labels the pictures

from profile import *
from button import *
from graphics import *
from character_profiles import *
import random
from questions import *
import os

win = GraphWin("Guess Who!", 1300, 700)
win.setCoords(0, 0, 1300, 700)
win.setBackground("darkgreen")

quit = Button(win, Point(1150, 25), 80, 30, "Quit")
quit.activate()

welcome_rect = Rectangle(Point(500, 250), Point(700, 450))
welcome_rect.draw(win)
welcome_rect.setFill("yellow")
welcome_rect.setOutline("black")
welcome_txt = Text(Point(600, 350), "Welcome to Guess Who!")
welcome_txt.draw(win)

start = Button(win, Point(600, 300), 100, 30, "Start")
start.activate()

pt = win.getMouse() 

def check_entry(entry, mystery) :
    # make sure user isnt entering anything but game names
    entry_text = entry.getText()
    entrytxt = entry_text.capitalize()
    lost = Text(Point(600, 500), "You lost!")
    won = Text(Point(600, 500), "You won!")
    quit_win = Text(Point(600, 490), "Press Quit to close the window")
    mystery_name = mystery.getName()
    if entrytxt == mystery_name :
        won.draw(win)
        quit_win.draw(win)
    elif entrytxt != mystery_name:
        lost.draw(win)
        quit_win.draw(win)

mystery_user = random.choice(names)
print(f"User: {mystery_user}")
mystery_comp = random.choice(char_list)
print("Comp:", mystery_comp.getName())

if start.clicked(pt) == True :
    welcome_txt.undraw()
    welcome_rect.undraw()

    while quit.clicked(pt) == False :
        # do a while loop for while user hasnt clicked guess or the computer 
        # hasnt guessed
        start.deactivate()
        start.move(1300, 800)

        # Done Button
        done = Button(win, Point(1012, 95), 150, 70, "DONE")
        done.activate()

        # Question/Guess Buttons
        Q1 = Button(win, Point(926, 260), 152, 75, "Is your person's"
        "\nhair blonde?")
        Q1.activate()

        Q2 = Button(win, Point(1100, 260), 152, 75, "Is your person"
        "\nwearing a glasses?")
        Q2.activate()

        Q3 = Button(win, Point(926, 177), 152, 75, "Does your person"
        "\nhave facial hair?")
        Q3.activate()

        # Guess Button
        guess = Button(win, Point(1100, 177), 152, 75, "GUESS")
        guess.activate()
                
        # Bottom Row Buttons
        alfred_img = Image(Point(350, 75), "alfred.gif")
        alfred_img.draw(win)
        p1 = Button(win, Point(350, 37), 70, 32, "Alfred")
        p1.activate()

        claire_img = Image(Point(450, 75), "claire.gif")
        claire_img.draw(win)
        p2 = Button(win, Point(450, 37), 70, 32, "Claire")
        p2.activate()

        david_img = Image(Point(550, 75), "david.gif")
        david_img.draw(win)
        p3 = Button(win, Point(550, 37), 70, 32, "David")
        p3.activate()

        george_img = Image(Point(650, 75), "george.gif")
        george_img.draw(win)
        p4 = Button(win, Point(650, 37), 70, 32, "George")
        p4.activate()

        alex_img = Image(Point(750, 75), "alex.gif")
        alex_img.draw(win)
        p5 = Button(win, Point(750, 37), 70, 32, "Alex")
        p5.activate()

        # Middle Row Buttons
        mary_img = Image(Point(350, 200), "mary.gif")
        mary_img.draw(win)
        p6 = Button(win, Point(350, 162), 70, 32, "Mary")
        p6.activate()

        philip_img = Image(Point(450, 200), "philip.gif")
        philip_img.draw(win)
        p7 = Button(win, Point(450, 162), 70, 32, "Philip")
        p7.activate()

        susan_img = Image(Point(550, 200), "susan.gif")
        susan_img.draw(win)
        p8 = Button(win, Point(550, 162), 70, 32, "Susan")
        p8.activate()

        paul_img = Image(Point(650, 200), "paul.gif")
        paul_img.draw(win)
        p9 = Button(win, Point(650, 162), 70, 32, "Paul")
        p9.activate()

        max_img = Image(Point(750, 200), "max.gif")
        max_img.draw(win)
        p10 = Button(win, Point(750, 162), 70, 32, "Max")
        p10.activate()

        # Top Row Buttons
        eric_img = Image(Point(350, 325), "eric.gif")
        eric_img.draw(win)
        p11 = Button(win, Point(350, 280), 70, 32, "Eric")
        p11.activate()

        bill_img = Image(Point(450, 325), "bill.gif")
        bill_img.draw(win)
        p12 = Button(win, Point(450, 280), 70, 32, "Bill")
        p12.activate()

        bernard_img = Image(Point(550, 325), "bernard.gif")
        bernard_img.draw(win)
        p13 = Button(win, Point(550, 280), 70, 32, "Bernard")
        p13.activate()

        anne_img = Image(Point(650, 325), "anne.gif")
        anne_img.draw(win)
        p14 = Button(win, Point(650, 280), 70, 32, "Anne")
        p14.activate()

        joe_img = Image(Point(750, 325), "joe.gif")
        joe_img.draw(win)
        p15 = Button(win, Point(750, 280), 70, 32, "Joe")
        p15.activate()

        # Answer Buttons
        yes = Button(win, Point(925, 335), 150, 50, "YES")
        yes.activate()
        no = Button(win, Point(1100, 335), 150, 50, "NO")
        no.activate()

        # Mystery Card Position
        user_mys_label = Text(Point(160, 350), "Your mystery person is:")
        user_mys_label.draw(win)
        for f in os.listdir('.') :
            if f.endswith('_mys.gif') :
                mys_user_img = mystery_user.lower() + '_mys.gif'
        mys_img = Image(Point(160, 200), mys_user_img)
        mys_img.draw(win)

        if guess.clicked(pt) == True :
            Q1.deactivate()
            Q2.deactivate()
            Q3.deactivate()
            p1.deactivate()
            p2.deactivate()
            p3.deactivate()
            p4.deactivate()
            p5.deactivate()
            p6.deactivate()
            p7.deactivate()
            p8.deactivate()
            p9.deactivate()
            p10.deactivate()
            p11.deactivate()
            p12.deactivate()
            p13.deactivate()
            p14.deactivate()
            p15.deactivate()
            yes.deactivate()
            no.deactivate()
            try :
                guess_entry = Entry(Point(600, 425), 50)
                guess_entry.draw(win)
                pt = win.getMouse()
                if done.clicked(pt) == True :
                    check_entry(guess_entry, mystery_comp)
            except :
                error_text = Text(Point(600, 425), "Error occured. Quit Game.")
                error_text.draw(win)
                

        pt = win.getMouse()

win.close()
