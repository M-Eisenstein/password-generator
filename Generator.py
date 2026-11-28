import secrets
import random
import math

password = ""
char_pool = 0
lowercase = ["a","b","c","d","e","f","g","h","i","j","k","l","m",
             "n","o","p","q","r","s","t","u","v","w","x","y","z"]

uppercase = ["A","B","C","D","E","F","G","H","I","J","K","L","M",
             "N","O","P","Q","R","S","T","U","V","W","X","Y","Z"]

digits = ["0","1","2","3","4","5","6","7","8","9"]

symbols = ["!","\"","#","$","%","&","'","(",")","*","+",",","-",".","/",
           ":",";","<","=",">","?","@","[","\\","]","^","_","`","{","|","}","~"]



def make_password(length, all_lists, use_dashes):
    characters = []

    for i in range(length):
        chosen_list = secrets.choice(all_lists)
        characters.append(secrets.choice(chosen_list))

    scrambled = []

    while characters:
        pick = secrets.choice(characters)
        scrambled.append(pick)
        characters.remove(pick)

    password = "".join(scrambled)

    if use_dashes:
        chunks = [password[i:i+6] for i in range(0, len(password), 6)]
        password = "-".join(chunks)

    return password



while True: #length
    try:
        length = int(input("How long do you want your password? "))
        if length > 0:
            break
    except:
        TypeError


#//////////////////////////////////////////////////////////////////////////////
#Lists used

available = {
    "lowercase": lowercase,
    "uppercase": uppercase,
    "digits": digits,
    "symbols": symbols,
}

while True:
    all_lists = []

    for name, chars in available.items():
        answer = input(f"Do you want {name}? (y/n) ").strip().lower()
        if answer in ("y", "yes"):
            all_lists.append(chars)

    if all_lists:
        break
    print("Pick at least one list.")


#////////////////////////////////////////////////////////////////////////////////
#add Dash?

while True:
    answer = input("Add a dash every 6 characters? (y/n) ").strip().lower()
    if answer in ("y", "yes", "n", "no"):
        break
    print("Please type y or n.")

use_dashes = answer in ("y", "yes")



#////////////////////////////////////////////////////////////////////////////////
    

#Strengh
for chars in all_lists:
    char_pool += len(chars)

R_Term = math.log(char_pool, 2)
L_Term = length

bits = R_Term*L_Term  # bits = logbase2(R)*L -- where R is chariter pool, and L in lengh

strength = ""

if bits <= 40:
    strength = "weak"
elif bits > 40 and bits <= 80:
    strength = "normal"
elif bits > 80 and bits <= 100:
    strength = "strong"
else:
    strength = "very-strong"

#//////////////////////////////////////////////////////////////////////////////////////////////
print(f"Your password is {strength}, about {round(bits)} bits.")
while True:
    print(f"Your Password Is: \n{make_password(length, all_lists, use_dashes)}")
    while True:
        command = input('Type "new" for another password or "quit" to exit: ').strip().lower()
        if command in ("new", "quit"):
            break
        print('Please type "new" or "quit".')

    if command == "quit":
        break




    
