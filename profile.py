#profile.py

class Profile :
    '''The Profile class allows us to access character profiles as objects.
    Attributes include the character's name, their hair colour, whether or not 
    they have facial hair and whether or not they have glasses. When requested,
    any of these attributes of an object can be shown.'''

    def __init__(self, name, hair_colour, facial_hair, hat) :
        '''Creates a profile object with attributes including the name of the 
        object, the object's hair colour, whether or not the object has facial
        hair and whether or not the object is wearing a hat. '''
        self.name = name
        self.hair_colour = hair_colour
        self.facial_hair = facial_hair 
        self.hat = hat

    def getName(self) :
        '''Returns the name of the object.'''
        return self.name

    def getHairColour(self) :
        '''Returns the hair colour of the object.'''
        return self.hair_colour

    def getFacialHair(self) :
        '''Returns whether or not the object has facial hair.'''
        return self.facial_hair
        
    def getHat(self) :
        '''Returns whether or not the object has a hat on.'''
        return self.hat
    

