meme_dict = {
            "hola": "sauldo",
            "planta": "organismo que hace fotosintesis",
            "gato":"animalito peludo"
            
            }

for i in range(5):
    word = input( "Escribe una palabra que no entiendas : ")
    if word in meme_dict.keys():
       print (meme_dict[word])
    # ¿Qué debemos hacer si se encuentra la palabra?
else:
     print("no encuentro esa palabra")
    # ¿Qué hacer si no se encuentra la palabra?
