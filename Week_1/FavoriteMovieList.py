filmler = []

for i in range(3):
    film_isim = input("Film adi giriniz: ")
    filmler.append(film_isim)

print("Film listem: ", filmler)
print("İlk film: ", filmler[0])
print("Son film: ", filmler[-1])
print("Toplam film sayisi: ", len(filmler))
