class Person:
  def __init__(self, name, color1, age):
    self.name = name
    self.hair = color1
    self.age = age


mystper = Person("Ruchi", "brown", 19)


plist = []   
mystlist = []
plist.append(Person("Kuki", "black", 12))
plist.append(Person("Jane", "black", 11))
plist.append(Person("aichelle", "brown", 16))
plist.append(Person("Ruchi", "brown", 19))
plist.append(Person("Olivia", "blond", 19))
plist.append(Person("Emma", "black", 16))
plist.append(Person("ava", "brown", 18))
plist.append(Person("Olivia", "blond", 21))
plist.append(Person("Sophia", "blond", 10))
plist.append(Person("Julia", "blond", 18))




# Python program for implementation of Bubble Sort
sortvar = "age"
age = "age"


def bubbleSort(list, sortvar, attr_val):
    print("i am here 1")
    count = 0
    n = len(list)
    sortvar = "name" 
    print(attr_val)
    # traverse the array from 0 to n-i-1
    # Swap if the element found is greater
    # than the next element
    if sortvar == "name" :
        if attr_val == "a" :
            for i in range(n-1) :
                for j in range(0, n-i-1) :
                    
                    print("i am here 2")
                    if list[j].name.startswith(attr_val) == False and list[j+1].name.startswith(attr_val) == True:
                        print("i am here 3")
                        c = list[j]
                        list[j] = list[j+1]
                        list[j+1] = c
                        count += 1
                        print("i am here")
    if count == 0 :
        return list 
    else :
        return bubbleSort(list, sortvar, attr_val) 
'''
            if sortvar == "age" :
                if plist[j].age > plist[j + 1].age :
                    plist[j], plist[j + 1] = plist[j + 1], plist[j]
            if sortvar == "hair" :
                if plist[j].hair > plist[j + 1].hair :
                    plist[j], plist[j + 1] = plist[j + 1], plist[j]
            if sortvar == "name" :
                if plist[j].name > plist[j + 1].name :
                    plist[j], plist[j + 1] = plist[j + 1], plist[j]
'''
# Driver code to test above

'''bubbleSort(plist, "age")
print ("======================")
print ("Sorted array is: AGE OF THE PERSON")
for i in range(len(plist)):
	print (plist[i].name, plist[i].age, plist[i].hair)

bubbleSort(plist, "hair")
print ("======================")
print ("Sorted array is: HAIR COLOR")
for i in range(len(plist)):
	print (plist[i].name, plist[i].age, plist[i].hair)

bubbleSort(plist, "name")
print ("======================")

print ("Sorted array is: NAME OF THE PERSON")
for i in range(len(plist)):
	print (plist[i].name, plist[i].age,  plist[i].hair)

print ("======================")'''


def mystperson(plist, mystper, mystattribute, mystattributeval, attr_val) :
    bubbleSort(plist, mystattribute, attr_val)

    if mystattribute == "name":
        for i in range(len(plist)):
            '''print(len(plist))
            print(i)
            print(plist[i].hair, plist[i].name, plist[i].age)'''
        # calling method 
            if plist[i].name == haircolor:
                mystlist.append(plist[i])

val = input("Enter your value (name): ")
print(val)


haircolor = input("Enter your value (blond/black/brown): ")
print(haircolor)

attr_val = "a"

mystperson(plist, mystper, val, haircolor, attr_val)

for i in range(len(plist)):
	print (plist[i].name, plist[i].age,  plist[i].hair)
             
print ("mystperon ")

for i in range(len(mystlist)):
	print (mystlist[i].name, mystlist[i].age,  mystlist[i].hair)


'''
for obj in plist:
    # calling method 
    print(obj.name)
'''
