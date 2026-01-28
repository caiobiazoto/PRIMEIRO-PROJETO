meme_dict = {
            "CRINGE": "Algo vergonhoso ou constrangedor",
            "STALKEAR": "Investigar a vida de alguém online",
            'LAG':'quando algo esta travado'
            }
word = input("Digite uma palavra moderna que você não entende  ")
if word in meme_dict.keys():
    print(meme_dict[word])
else:
    print('essa palavra não consta no nosso dicionario' )
