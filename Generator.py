import secrets
import random

password = ""

while True:
    try:
        length = int(input("How long do you want you password?"))
        if length > 0:
            break
    except:
        TypeError


lowercase = ["a","b","c","d","e","f","g","h","i","j","k","l","m",
             "n","o","p","q","r","s","t","u","v","w","x","y","z"]

uppercase = ["A","B","C","D","E","F","G","H","I","J","K","L","M",
             "N","O","P","Q","R","S","T","U","V","W","X","Y","Z"]

digits = ["0","1","2","3","4","5","6","7","8","9"]

symbols = ["!","\"","#","$","%","&","'","(",")","*","+",",","-",".","/",
           ":",";","<","=",">","?","@","[","\\","]","^","_","`","{","|","}","~"]
all_lists = [lowercase, uppercase, digits, symbols]
characters = []


for i in range(length):
    chosen_list = secrets.choice(all_lists)   
    characters.append(secrets.choice(chosen_list))  

#21print(characters)

scrambled = []

while characters:
    pick = secrets.choice(characters)
    scrambled.append(pick)
    characters.remove(pick)

#print(scrambled)

password = "".join(scrambled)  

#print(password)


chunks = []
for i in range(0, len(password), 6):
    chunks.append(password[i:i+6])


password = "-".join(chunks)

print(password)
