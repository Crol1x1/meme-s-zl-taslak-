meme_sozlugu = {
            "CRINGE": "Garip ya da utandırıcı bir şey",
            "LOL": "Komik bir şeye verilen cevap",
            "ROFL": "ROFL bir şakaya karşılıktır, LOL gibidir",
            "SHEESH":"onaylamamak",
            "CREEPY":"korkunç",
            "AGGRO": "agresifleşmek/sinirlenmek",
            "FOLK VALLEY":"korkunç şekilde ölmek",
            "AURA":"dolaylı yada belirbi bir sebepten havalı olmak",
            "W":"bu iyi birşey yapmak anlamına gelir",
            "L":"bu kötü birşey yapmak anlamına gelir",
            

    
            }

kelime = input("Anlamadığınız bir kelime yazın (hepsini büyük harflerle yazın!): ")

if kelime in meme_sozlugu.keys():
    print(meme_sozlugu[kelime])
else:
    print("Henüz bu kelimeye sahip değiliz... Ama üzerinde çalışıyoruz!")
