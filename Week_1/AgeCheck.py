yas = int(input("Yaşinizi giriniz: "))

if yas < 0 :
    print("Geçersiz bir yaş girdiniz.")

elif yas >= 18:
    print("Reşitsiniz.")

else:
    print("Reşit değilsiniz.")

dogum_yili = int(input("Doğum tarihinizi giriniz."))
hesaplanan_yas = 2025 - dogum_yili

print("2015 yilina göre yaşiniz: ", hesaplanan_yas)
