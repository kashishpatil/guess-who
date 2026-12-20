from graphics import *
from profile import *

# The questions that the user and the computer can choose from when asking
# each other.
q1 = "Does your person have facial hair?"
q2 = "Is your person wearing a hat?"
q3 = "Is your person's hair black?"
q4 = "Is your person's hair brown?"
q5 = "Is your person's hair blonde?"
q6 = "Is your person's hair red?"
q7 = "Is your person's hair white?"
q8 = "Does your person's name start with an A?"
q9 = "Does your person's name have an I in it?"

# A list of the questions 
question_list = [[q1, q2, q3]
                ,[q4, q5, q6]
                ,[q7, q8, q9]]

# Define hair_colour_q to answer questions regarding hair colour
def hair_colour_q(mystery_comp, hair_colour) :
    '''Returns a yes or no answer based the on the hair colour in the question
    and the hair colour of the mystery person.
    
    Args :
        mystery_comp (obj) : computer's mystery person 
        hair_colour (str) : hair colour asked in the question
    Returns :
        answer (str) : answer to the question regarding hair colour
    '''
    myst_col = mystery_comp.getHairColour()
    if myst_col == hair_colour :
        answer = "Yes"
    else :
        answer = "No"
    return answer
        
