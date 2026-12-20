# Name : Kashish Patil
# Course Code : ICS4UR
# Teacher : Mr. Sudhu
# Date : 1/10/2022 - 1/24/2022
# Description : Guess Who! game for the final project.

from profile import *
from button import *
from graphics import *
from character_profiles import *
from questions import *
import random
import os

# Main Guess Who! dark green window 
win = GraphWin("Guess Who!", 1475, 700)
win.setCoords(0, 0, 1475, 700)
win.setBackground("darkgreen")

# Welcome box that gives instructions to the user
welcome_rect = Rectangle(Point(430, 240), Point(1045, 450))
welcome_rect.draw(win)
welcome_rect.setFill("yellow")
welcome_rect.setOutline("black")
welcome_txt = Text(Point(738, 420), "Welcome to Guess Who!")
welcome_txt.setStyle("bold")
welcome_txt_2 = Text(Point(738, 350), "Instructions: Start by asking a " 
"question from the questions\n on the right-hand side. The computer will"
" answer and you can knock down any\n characters that don't fit the criteria."
" Next, the computer \nwill ask you a question and you can answer it with a" 
" yes or a no.\n This will go on until either player chooses to guess the "
"other player's mystery character! \nPress Start to begin!")
welcome_txt.draw(win)
welcome_txt_2.draw(win)

# Start button allows user to start game
start = Button(win, Point(738, 270), 100, 30, "Start")
start.activate()

# Ending statements for game
lost = Text(Point(738, 457), "You lost!")
won = Text(Point(738, 457), "You won!")
quit_win = Text(Point(738, 437), "The window will close in a moment!")

# Define check_entry_guess(entry, mystery) to check user's guess
def check_entry_guess(entry, mystery) :
    ''' Checks the guess entry from the user and draws a text object that tells
    the user whether they won or lost the game and that the game will end in a
    a few seconds.

    Args :
        entry: Entry object
        mystery: Profile object

    Returns :
        prints win/lose statement on window: Text object
        prints game closing statement: Text object

    '''
    # Takes the user's entry and converts it to a capitallized string value
    entry_text = entry.getText()
    entrytxt = entry_text.capitalize()
    
    # Statements printed out by the function
    mystery_name = mystery.getName()

    quit_win.draw(win)
    # If the user's guess is correct, the function lets the user know that they
    # won and they can close the window.
    if entrytxt == mystery_name :
        won.draw(win)
        time.sleep(4)
        win.close()
    # If the user's guess is correct, the function lets the user know that they
    # won and they can close the window.
    elif entrytxt != mystery_name:
        lost.draw(win)
        time.sleep(4)
        win.close()


# Mystery Cards
## User's mystery card
mystery_user = random.choice(names)
print(f"User: {mystery_user}")
## Computer's mystery card
mystery_comp = random.choice(char_list)
print("Comp:", mystery_comp.getName())

pt = win.getMouse() 

# Start game once Start is clicked
if start.clicked(pt) == True :

    # Get rid of previous objects for next screen
    welcome_txt.undraw()
    welcome_txt_2.undraw()
    welcome_rect.undraw()
    start.deactivate()
    start.move(1300, 800)

    # Computer "Cards" - visually represents the computer as a player
    comp_cards = Image(Point(738, 600), "comp_card.gif")
    comp_cards.draw(win)

    # Done Button
    done = Button(win, Point(1070, 185), 150, 70, "DONE")
    done.activate()

    # Label above question buttons
    questions_label = Text(Point(1322, 400), "Questions:")
    questions_label.draw(win)
    questions_label.setStyle("bold")

    # Question buttons - buttons with questions for question list
    Q1 = Button(win, Point(1322, 370), 300, 25, question_list[0][0])
    Q1.activate()

    Q2 = Button(win, Point(1322, 335), 300, 25, question_list[0][1])
    Q2.activate()

    Q3 = Button(win, Point(1322, 300), 300, 25, question_list[0][2])
    Q3.activate()

    Q4 = Button(win, Point(1322, 265), 300, 25, question_list[1][0])
    Q4.activate()

    Q5 = Button(win, Point(1322, 230), 300, 25, question_list[1][1])
    Q5.activate()

    Q6 = Button(win, Point(1322, 195), 300, 25, question_list[1][2])
    Q6.activate()

    Q7 = Button(win, Point(1322, 160), 300, 25, question_list[2][0])
    Q7.activate()

    Q8 = Button(win, Point(1322, 125), 300, 25, question_list[2][1])
    Q8.activate()

    Q9 = Button(win, Point(1322, 90), 300, 25, question_list[2][2])
    Q9.activate()
            
    # Character Buttons - bottom row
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

    # Character Buttons - middle row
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

    # Character Buttons - top row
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

    # Character button List
    button_list = [p1, p2, p3, p4, p5, p6, p7, p8, p9, p10, p11, p12, p13,
    p14, p15]

    # User answer buttons
    yes = Button(win, Point(905, 280), 150, 75, "YES")
    yes.activate()
    no = Button(win, Point(1070, 280), 150, 75, "NO")
    no.activate()

    # Guess button for user
    guess = Button(win, Point(905, 185), 150, 75, "GUESS")
    guess.activate()

    # Mystery Card Position - prints the mystery card on the window
    user_mys_label = Text(Point(160, 355), "Your mystery person is:")
    user_mys_label.draw(win)
    user_mys_label.setStyle("bold")
    for f in os.listdir('.') :
        if f.endswith('_mys.gif') :
            mys_user_img = mystery_user.lower() + '_mys.gif'
    mys_img = Image(Point(160, 200), mys_user_img)
    mys_img.draw(win)

    # Box that displays the computer's answers and questions and the user's 
    # status when asking a question
    answer_question_box = Rectangle(Point(581, 427), Point(896, 470))
    answer_question_box.setFill("lightgray")
    answer_question_box.draw(win)

    # Runs the game and its rounds while either player has not guessed
    while guess.clicked(pt) == False or len(char_list) > 3:

        # Shows user's status when deciding on a question
        user_asking = Text(Point(738, 450), "User is asking...")
        user_asking.draw(win)
        
        pt = win.getMouse()
        # Break the while loop if either player guesses
        if guess.clicked(pt) == True or len(char_list) <= 3 :
            break

        # User goes first by pressing a question button to ask a question and 
        # the computer answers depending on the question asked
        if Q1.clicked(pt) == True :
            user_asking.undraw()
            ans = mystery_comp.getFacialHair()
            answer_comp = Text(Point(738, 450), "Computer says: " + ans)
            answer_comp.draw(win)
        elif Q2.clicked(pt) == True :
            user_asking.undraw()
            ans = mystery_comp.getHat()
            answer_comp = Text(Point(738, 450), "Computer says: " + ans)
            answer_comp.draw(win)
        elif Q3.clicked(pt) == True :
            user_asking.undraw()
            ans = hair_colour_q(mystery_comp, "black")
            answer_comp = Text(Point(738, 450), "Computer says: " + ans)
            answer_comp.draw(win)
        elif Q4.clicked(pt) == True :
            user_asking.undraw()
            ans = hair_colour_q(mystery_comp, "brown")
            answer_comp = Text(Point(738, 450), "Computer says: " + ans)
            answer_comp.draw(win)
        elif Q5.clicked(pt) == True :
            user_asking.undraw()
            ans = hair_colour_q(mystery_comp, "blonde")
            answer_comp = Text(Point(738, 450), "Computer says: " + ans)
            answer_comp.draw(win)
        elif Q6.clicked(pt) == True :
            user_asking.undraw()
            ans = hair_colour_q(mystery_comp, "red")
            answer_comp = Text(Point(738, 450), "Computer says: " + ans)
            answer_comp.draw(win)
        elif Q7.clicked(pt) == True :
            user_asking.undraw()
            ans = hair_colour_q(mystery_comp, "white")
            answer_comp = Text(Point(738, 450), "Computer says: " + ans)
            answer_comp.draw(win)
        elif Q8.clicked(pt) == True :
            user_asking.undraw()
            ans = mystery_comp.getName()
            if ans.startswith("A") :
                answer_comp = Text(Point(738, 450), "Computer says: yes")
            else :
                answer_comp = Text(Point(738, 450), "Computer says: no")
            answer_comp.draw(win)
        elif Q9.clicked(pt) == True :
            user_asking.undraw()
            ans = mystery_comp.getName()
            if "i" in ans:
                answer_comp = Text(Point(738, 450), "Computer says: yes")
            else :
                answer_comp = Text(Point(738, 450), "Computer says: no")
            answer_comp.draw(win)

        # Allow user to knock down any characters that don't fit the criteria
        while done.clicked(pt) == False :
            pt = win.getMouse()
            for buttons in button_list :
                if buttons.clicked(pt) == True :
                    buttons.deactivate()
        
        # Allow the computer to ask a question once the user is done knocking
        # down characters
        if done.clicked(pt) == True :
            answer_comp.undraw()
            computer_asks = Text(Point(738, 450), "Computer is asking...")
            computer_asks.draw(win)
            time.sleep(2)
            computer_asks.undraw()
            comp_q_list = random.choice(question_list)
            comp_q = random.choice(comp_q_list)
            comp_q_asked = Text(Point(738, 450), comp_q)
            comp_q_asked.draw(win)

        # Sort the list of characters depending on the question asked
        n = len(char_list)
        if "name" in comp_q :
            bubbleSort(char_list, "name")
        elif "person's hair" in comp_q :
            bubbleSort(char_list, "person's hair")
        elif "facial hair" in comp_q :
            bubbleSort(char_list, "facial hair")
        elif "hat" in comp_q :
            bubbleSort(char_list, "hat")
        
        # Declare updated list for char_list
        updated_char_list = []

        pt2 = win.getMouse()
        # Update updated_char_list based on user's answers
        ## If user clicks yes, add all profile objects that have that certain 
        ## attribute into the updated_char_list
        if yes.clicked(pt2) == True :
            comp_q_asked.undraw()
            if comp_q == question_list[0][0] :
                for person in char_list :
                    if person.getFacialHair() == "yes" :
                        updated_char_list.append(person)
            elif comp_q == question_list[0][1] :
                for person in char_list :
                    if person.getHat() == "yes" :
                        updated_char_list.append(person)
            elif comp_q == question_list[0][2] :
                for person in char_list :
                    if person.getHairColour() == "black" :
                        updated_char_list.append(person)
            elif comp_q == question_list[1][0] :
                for person in char_list :
                    if person.getHairColour() == "brown" :
                        updated_char_list.append(person)
            elif comp_q == question_list[1][1] :
                for person in char_list :
                    if person.getHairColour() == "blonde" :
                        updated_char_list.append(person)
            elif comp_q == question_list[1][2] :
                for person in char_list :
                    if person.getHairColour() == "red" :
                        updated_char_list.append(person)
            elif comp_q == question_list[2][0] :
                for person in char_list :
                    if person.getHairColour() == "white" :
                        updated_char_list.append(person)
            elif comp_q == question_list[2][1] :
                for person in char_list :
                    char_name = person.getName()
                    if char_name.startswith("A") == True:
                        updated_char_list.append(person)
            elif comp_q == question_list[2][2] :
                for person in char_list :
                    char_name = person.getName()
                    if "i" in char_name:
                        updated_char_list.append(person)


        ## If user clicks no, add all profile objects that do not have that 
        ## certain attribute into the updated_char_list
        elif no.clicked(pt2) == True :
            comp_q_asked.undraw()
            if comp_q == question_list[0][0] :
                for person in char_list :
                    if person.getFacialHair() == "yes" :
                        pass
                    else :
                        updated_char_list.append(person)
            elif comp_q == question_list[0][1] :
                for person in char_list :
                    if person.getHat() == "yes" :
                        pass
                    else :
                        updated_char_list.append(person)
            elif comp_q == question_list[0][2] :
                for person in char_list :
                    if person.getHairColour() == "black" :
                        pass
                    else :
                        updated_char_list.append(person)
            elif comp_q == question_list[1][0] :
                for person in char_list :
                    if person.getHairColour() == "brown" :
                        pass
                    else :
                        updated_char_list.append(person)
            elif comp_q == question_list[1][1] :
                for person in char_list :
                    if person.getHairColour() == "blonde" :
                        pass
                    else :
                        updated_char_list.append(person)
            elif comp_q == question_list[1][2] :
                for person in char_list :
                    if person.getHairColour() == "red" :
                        pass
                    else :
                        updated_char_list.append(person)
            elif comp_q == question_list[2][0] :
                for person in char_list :
                    if person.getHairColour() == "white" :
                        pass
                    else :
                        updated_char_list.append(person)
            elif comp_q == question_list[2][1] :
                for person in char_list :
                    char_name = person.getName()
                    if char_name.startswith("A") == True:
                        pass
                    else :
                        updated_char_list.append(person)
            elif comp_q == question_list[2][2] :
                for person in char_list :
                    char_name = person.getName()
                    if "i" in char_name:
                        pass 
                    else :
                        updated_char_list.append(person)

        # Testing purposes : print the list before the question is answered 
        # and after the question is answered, allows us to see if the list is
        # greater than or equal to 3, if the correct objects are being added 
        # and if the list is sorted accordingly
        name_list = []
        for j in char_list :
            name_list.append(j.getName())
        print(name_list)
        print("_________________________")
        char_list = updated_char_list.copy()
        name_list2 = []
        for j in char_list :
            name_list2.append(j.getName())
        print(name_list2)


    # If either player chooses to guess, almost all buttons visible on the window
    # are deactivated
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
    Q1.deactivate()
    Q2.deactivate()
    Q3.deactivate()
    Q4.deactivate()
    Q5.deactivate()
    Q6.deactivate()
    Q7.deactivate()
    Q8.deactivate()
    Q9.deactivate()

    # If the user chooses to guess, all buttons but done are deactivated until
    # the user presses it.
    if guess.clicked(pt) == True :
        user_asking.undraw()
        guess.deactivate()
        # A try and except is included for the entry. 
        # If the entry is valid, it is checked for the correct answer, the 
        # correct message is printed on the window and the window closes in 4 
        # seconds.
        try :
            guess_entry = Entry(Point(738, 415), 50)
            guess_entry.draw(win)
            pt = win.getMouse()
            if done.clicked(pt) == True :
                done.deactivate()
                check_entry_guess(guess_entry, mystery_comp)
        # If the entry is not valid, an error message is printed on the window
        # and the window closes in 4 seconds.
        except :
            done.deactivate()
            error_text = Text(Point(600, 450), "Error occured. The window will"
            " close shortly.")
            error_text.draw(win)
            time.sleep(4)
            win.close()

    # If the character list with the profile objects is less than or equal to 
    # 3, the computer guesses. Based on it's answer, a win or lose message is 
    # printed on the window and the user is told the window will close in 4 
    # seconds. Then, the window closes after 4 seconds.
    elif len(char_list) <= 3 :
        user_asking.undraw()
        guess.deactivate()
        done.deactivate()
        comp_guess = random.choice(char_list) 
        comp_guess_txt = comp_guess.getName()
        Point(738, 600)
        comp_guess_rect = Rectangle(Point(588, 490), Point(888, 690))
        comp_guess_rect.setFill("blue")
        comp_guess_rect.draw(win)
        comp_guess_q = "Computer guesses: " + comp_guess_txt
        comp_myst_guess = Text(Point(738, 600), comp_guess_q)
        comp_myst_guess.draw(win)

        if comp_guess_txt == mystery_user :
            lost.draw(win)
            quit_win.draw(win)
            time.sleep(4)
            win.close()
        else :
            won.draw(win)
            quit_win.draw(win)
            time.sleep(4)
            win.close()


win.close()
