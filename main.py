print("Hi.")

meme_dict = {
            "CRINGE": "Something weird or embarrassing",
            "LOL": "A common response to something funny ",
            "ROFL": "A response to a joke",
            "SHEESH": "Slight disapproval",
            "CREEPY": "Scary, Ominous",
            "TO AGGRO": "To get aggressive or angry"
}

for i in range(5):
    word = input("Type in a word that you don't understand in UPPERCASE")
    
    if word in meme_dict.keys(): 
        print(meme_dict[word])
    else:
        print("ERROR - NOT FOUND")
