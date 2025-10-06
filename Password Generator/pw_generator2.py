import random
numb =['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
alphabets = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j',
             'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't',
             'u', 'v', 'w', 'x', 'y', 'z','A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J',
             'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T',
             'U', 'V', 'W', 'X', 'Y', 'Z']

symbols = ['!', '@', '#', '$', '%', '^', '&', '*', '(', ')',
           '-', '_', '=', '+', '[', ']', '{', '}', ';', ':',
           "'", '"', '\\', '|', ',', '.', '<', '>', '/', '?', '`', '~']

length_pass = int(input("enter the length of password"))

password = []
if length_pass<=5:
    print("paswword length must be grater than 5")
else:
    n_numb = int(input("enter the numbers you want:"))
    n_alphabets = int(input("enter the alphabets you want:"))
    n_symbols = int(input("enter the symbols you want:"))
    if n_alphabets+n_numb+n_symbols != length_pass:
        print("cannot generate password,sum of sym alph and numb must be equal to length")
    else:    
        for i in range(1,n_alphabets+1):
         password+= random.choice(alphabets)    
        for i in range(1,n_symbols+1):
         password+= random.choice(symbols)   
        for i in range(1,n_numb+1):
         password+= random.choice(numb)    
        print(password)
        random.shuffle(password)
        print(password)

        strong_password = ""
        for char in password:
           strong_password+=char
        print(strong_password)   