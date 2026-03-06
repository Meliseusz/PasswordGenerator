import random
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l',
            'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
alphabet_big = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L',
                'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
symbols = ['!', '@', '#', '$', '%', '^', '*', '(', ')']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']

while True:
    password_in = []

    alphabet_words = int(input("How many letters do you want in your password? "))
    alphabet_words_big = int(
        input("How many big letters do you want in your password? "))
    symbol_words = int(input("How many symbols do you want in your password? "))
    number_words = int(input("How many numbers do you want in your password? "))

    for _ in range(alphabet_words):
        password_in.append(random.choice(alphabet))
    for _ in range(alphabet_words_big):
        password_in.append(random.choice(alphabet_big))
    for _ in range(symbol_words):
        password_in.append(random.choice(symbols))
    for _ in range(number_words):
        password_in.append(random.choice(numbers))
    random.shuffle(password_in)

    pass_new = ""
    
    #simple way to convert list to string
    pass_new = ''.join(password_in)
   
    #for i in password_in:
     #   pass_new += i
    print(f"Your password is: {pass_new}")
    decision = input("Do you want to generate a new password? (y/n) ").lower()
    if decision != "y":
        print("Goodbye!")
        break
