urunler = {
    "apple": 3,
    "banana": 5,
    "bread": 2,
    "milk": 4
}

for key, value in urunler.items():
    print(key, ":", value)

sepet = []

for i in range(3):
    urun = input("Ürün adi giriniz: ")
    sepet.append(urun)

print("Alişveriş sepetiniz: ", sepet)

toplam = 0 

for urun in sepet:
    if urun in urunler:
        toplam += urunler[urun]
    else:
        print(urun, "ürünü mevcut değil")

print("Toplam fiyat: ", toplam)
