from email import charset
from profile import *
import profile

pllist = []
mystlist = []

pllist.append(Profile("alfred", "red", "yes", "no"))
pllist.append(Profile("claire", "red", "no", "yes"))
pllist.append(Profile("david", "blonde", "yes", "no"))
pllist.append(Profile("george", "white", "no", "yes"))
pllist.append(Profile("alex", "black", "yes", "no"))
pllist.append(Profile("mary", "brown", "no", "yes"))
pllist.append(Profile("philip", "black", "yes", "no"))
pllist.append(Profile("susan", "white", "no", "no"))
pllist.append(Profile("paul", "white", "no", "no"))
pllist.append(Profile("max", "brown", "yes", "no"))
pllist.append(Profile("eric", "blonde", "no", "yes"))
pllist.append(Profile("bill", "red", "yes", "no"))
pllist.append(Profile("bernard", "brown", "no", "yes"))
pllist.append(Profile("anne", "black", "no", "no"))
pllist.append(Profile("joe", "blonde", "no", "no"))

orglist = pllist.copy()

# Python program for implementation of Bubble Sort



def bubbleSort1(list, sortvar, attr_val, yes_no):
    #############################
    # This is a sorting function.
    #############################
    retlist = []
    n = len(list)
    
    print(attr_val)
    # traverse the array from 0 to n-i-1
    # Swap if the element found is greater
    # than the next element
    if sortvar == "name" :
        if attr_val == "a" or attr_val == "b" or attr_val == "c":
            for i in range(n-1) :
                for j in range(0, n-i-1) :
                    #print("i am here 2")
                    if list[j].name.startswith(attr_val) == False and list[j+1].name.startswith(attr_val) == True:
                        #print("i am here 3")
                        c = list[j]
                        list[j] = list[j+1]
                        list[j+1] = c
                        
    if sortvar == "haircolor" :
        if attr_val == "white" or attr_val == "black" or attr_val == "blonde" or attr_val == "red" or attr_val == "brown":
            for i in range(n) :
                for j in range(0, n-i) :
                    #print("i am here 2")
                    if list[j].hair_colour > list[j + 1].hair_colour :
                        list[j], list[j + 1] = list[j + 1], list[j]
                    

    if sortvar == "facialhair" :
        if attr_val == "yes" or attr_val == "no":
            for i in range(n-1) :
                for j in range(0, n-i-1) :
                    #print("i am here 2")

                    if list[j].facial_hair > list[j + 1].facial_hair :
                        list[j], list[j + 1] = list[j + 1], list[j]
    
    if sortvar == "hat" :
        if attr_val == "yes" or attr_val == "no":
            for i in range(n-1) :
                for j in range(0, n-i-1) :
                    #print("i am here 2")

                    if list[j].hat > list[j + 1].hat :
                        list[j], list[j + 1] = list[j + 1], list[j]
    

def updatelist(list, sortvar, attr_val, yes_no):
    #############################
    # This is a function.
    #############################
    retlist = []
    
    n = len(list)
    print("list" + str(n))
    
    print(attr_val)
    
    if sortvar == "name" :
        if attr_val == "a" or attr_val == "b" or attr_val == "c":
            for i in range(len(list)) :
                if list[i].name.startswith(attr_val) == True:
                    retlist.append(list[i])                    
        print("retlist" + str(len(retlist)))

    if sortvar == "haircolor" :
        if attr_val == "white" or attr_val == "black" or attr_val == "blonde" or attr_val == "red" or attr_val == "brown":
            for i in range(0, len(list)) :
                if yes_no == "yes" :
                    if list[i].hair_colour == attr_val :
                        retlist.append(list[i])
                    
                if yes_no == "no" :
                    if list[i].hair_colour == attr_val :
                        pass
                    else:
                        retlist.append(list[i])   
                                     
        print("retlist" + str(len(retlist)))

    if sortvar == "facialhair" :
        if attr_val == "yes" or attr_val == "no":
            for i in range(0, len(list)) :
                if list[i].facial_hair == attr_val:
                    retlist.append(list[i])                    
        print("retlist" + str(len(retlist)))
    
    if sortvar == "hat" :
        if attr_val == "yes" or attr_val == "no":
            for i in range(0, len(list)) :
                if list[i].hat == attr_val:
                    retlist.append(list[i])                    
        print("retlist" + str(len(retlist)))

    return retlist

    

sortvar = input("Enter Your Sort Variable (name/haircolor/facialhair/hat): ")
print(sortvar)

if sortvar == "name" :
    attr_val = input("name starts with (a/b/c/d): ")
    yes_no = "yes"
    print(attr_val)


if sortvar == "haircolor" :
    attr_val = input("name starts with (black/black/brown/brown/blonde/red/white): ")
    yes_no = input("yes/no")
    print(attr_val)


if sortvar == "facialhair" :
    attr_val = input("Facial Hair (yes/no): ")
    yes_no = "yes"
    print(attr_val)


if sortvar == "hat" :
    attr_val = input("Waering Hat (yes/no): ")
    yes_no = "yes"
    print(attr_val)



bubbleSort1(pllist, sortvar, attr_val, yes_no)

for i in range(len(pllist)):
	print (pllist[i].name, pllist[i].hair_colour,  pllist[i].facial_hair, pllist[i].hat)
print("+++++++++++++ sorted list end")
for i in range(len(orglist)):
	print (orglist[i].name, orglist[i].hair_colour,  orglist[i].facial_hair, orglist[i].hat)
print("+++++++++++++ original list end")

retlist = updatelist(pllist, sortvar, attr_val, yes_no)

for i in range(len(retlist)):
	print (retlist[i].name, retlist[i].hair_colour,  retlist[i].facial_hair, retlist[i].hat)


print ("mystperon ")

print("++++++++++++++++++++++++++++++++++++")
print("++++++++++++++++++++++++++++++++++++")
print(" printing original list")
for i in range(len(pllist)):
	print (pllist[i].name, pllist[i].hair_colour,  pllist[i].facial_hair, pllist[i].hat)
print("++++++++++++++++++++++++++++++++++++")
print("++++++++++++++++++++++++++++++++++++")
print(" copying the retlist to the original list")
pllist = retlist.copy()
print("++++++++++++++++++++++++++++++++++++")
print("++++++++++++++++++++++++++++++++++++")
print(" printing the original list after copying the retlist to the original list")
for i in range(len(retlist)):
	print (retlist[i].name, retlist[i].hair_colour,  retlist[i].facial_hair, retlist[i].hat)

