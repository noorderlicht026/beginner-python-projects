cumle = input("Bir cümle giriniz: ")

kelimeler = cumle.split()
print("Kelime sayisi:", len(kelimeler))

karakter_sayisi = len(cumle.replace(" ", ""))
print("Boşluklar hariç karakter sayisi: ", karakter_sayisi)

benzersiz_kelime = set(kelimeler)
print("Benzersiz kelimeler: ", benzersiz_kelime)

en_uzun_kelime = ""

for kelime in kelimeler:
    if len(kelime) > len(en_uzun_kelime):
        en_uzun_kelime = kelime
print("En uzun kelime: ", en_uzun_kelime)
