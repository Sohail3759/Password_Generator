import random
print("password generatr")

numb =['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
alphabets = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j',
             'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't',
             'u', 'v', 'w', 'x', 'y', 'z']
Alphabets = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J',
             'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T',
             'U', 'V', 'W', 'X', 'Y', 'Z']

symbols = ['!', '@', '#', '$', '%', '^', '&', '*', '(', ')',
           '-', '_', '=', '+', '[', ']', '{', '}', ';', ':',
           "'", '"', '\\', '|', ',', '.', '<', '>', '/', '?', '`', '~']

pasword = ""
length = int(input("length of password"))
# for i in range(length):
#     pasword+= random.choice(alphabets+Alphabets+symbols+numb)
# print(pasword)    
if length<=4:
    print("generate atleast 5 digit password")
else:
    for i in range(length):
      pasword+= random.choice(alphabets+Alphabets+symbols+numb)
print(pasword)    