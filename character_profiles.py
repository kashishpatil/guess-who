from profile import *

# Part 1 - Character Objects : Create a list of character objects for the 
# computer to traverse through
# Part 2 - Character Guess List : Create a list of the characters' names for 
# the guess entry to traverse through to make sure the user entered a valid 
# input

# Part 1 - Creating a list for all the character objects
char_list = []

# Part 1 - Adding the character objects to the list
char_list.append(Profile("Alfred", "red", "yes", "no"))
char_list.append(Profile("Claire", "red", "no", "yes"))
char_list.append(Profile("David", "blonde", "yes", "no"))
char_list.append(Profile("George", "white", "no", "yes"))
char_list.append(Profile("Alex", "black", "yes", "no"))
char_list.append(Profile("Mary", "brown", "no", "yes"))
char_list.append(Profile("Philip", "black", "yes", "no"))
char_list.append(Profile("Susan", "white", "no", "no"))
char_list.append(Profile("Paul", "white", "no", "no"))
char_list.append(Profile("Max", "brown", "yes", "no"))
char_list.append(Profile("Eric", "blonde", "no", "yes"))
char_list.append(Profile("Bill", "red", "yes", "no"))
char_list.append(Profile("Bernard", "brown", "no", "yes"))
char_list.append(Profile("Anne", "black", "no", "no"))
char_list.append(Profile("Joe", "blonde", "no", "no"))



# Part 2 - Create a list of the characters' names
names = ["Alfred", "Claire", "David", "George", "Alex", "Mary", "Philip", 
"Susan", "Paul", "Max", "Eric", "Bill", "Bernard", "Anne", "Joe"]



def bubbleSort(list, sortattr):
    ''' Returns a sorted list based on the attribute mentioned in the question.

    Args :
        list (lst) : list of profile objects
        sortvar (str) : attribute to sort list by
    Returns :
        sorted list (lst)
    '''
    n = len(list)
    count = 0
    
    # If the sorting attribute is "name", the list is sorted alphabetically by 
    # the name attribute of the objects alphabetically.
    if sortattr == "name" :
        for i in range(n-1) :
            for j in range(0, n-i-1) :
                if list[j].getName() > list[j+1].getName() :
                    c = list[j]
                    list[j] = list[j+1]
                    list[j+1] = c
                    count += 1

    # If the sorting attribute is "person's", the list is sorted alphabetically
    # by the hair colour attribute of the objects alphabetically.             
    if sortattr == "person's hair" :
        for i in range(n-1) :
            for j in range(0, n-i-1) :
                if list[j].getHairColour() > list[j + 1].getHairColour() :
                    c = list[j]
                    list[j] = list[j+1]
                    list[j+1] = c
                    count += 1
                
    # If the sorting attribute is "facial hair", the list is sorted 
    # alphabetically by the facial hair attribute of the objects 
    # alphabetically.
    if sortattr == "facial hair" :
        for i in range(n-1) :
            for j in range(0, n-i-1) :
                if list[j].getFacialHair() > list[j + 1].getFacialHair() :
                    c = list[j]
                    list[j] = list[j+1]
                    list[j+1] = c
                    count += 1

    # If the sorting attribute is "hat", the list is sorted alphabetically by 
    # the hat attribute of the objects alphabetically.
    if sortattr == "hat" :
        for i in range(n-1) :
            for j in range(0, n-i-1) :
                if list[j].getHat() > list[j + 1].getHat() :
                    c = list[j]
                    list[j] = list[j+1]
                    list[j+1] = c
                    count += 1

    # If the list is not sorted, it is returned
    if count == 0 :
        return list 
    # The list is sorted, it will continue until it can't anymore.
    else :
        return bubbleSort(list, sortattr)