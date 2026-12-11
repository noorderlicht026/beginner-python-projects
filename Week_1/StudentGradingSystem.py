ogrenciler = {}

for i in range(3):
    ogrenci = input("Öğrenci adi giriniz: ")

    notlar = []

    for j in range(3):
        notu = int(input("Öğrenci notu giriniz: "))
        notlar.append(notu)

    ogrenciler[ogrenci] = notlar

print(ogrenciler)

print("\nÖğrenci Notlari ve Ortalamalari")

for ogrenci, notlar in ogrenciler.items():
    ortalama = sum(notlar) / len(notlar)
    print(ogrenci, "Notlari: ", notlar)
    print(ogrenci, "Ortalamasi: ", ortalama)

en_yuksek_ortalama = 0
en_basarili_ogrenci = ""

for ogrenci, notlar in ogrenciler.items():
    ortalama = sum(notlar) / len(notlar)

    if ortalama > en_yuksek_ortalama:
        en_yuksek_ortalama = ortalama
        en_basarili_ogrenci = ogrenci

print("\nEn başarili öğrenci: ", en_basarili_ogrenci)
print("En yüksek ortalama: ", en_yuksek_ortalama)
