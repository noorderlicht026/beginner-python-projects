from functools import reduce

filmler = {

}

musteriler = {
    
}

menu = {
    "Popcorn": 6,
    "Cola": 3,
    "Water": 2,
    "Cips": 4
}

ucretler = (
    ("Hizmet bedeli", 0.05),
    ("Rezervasyon bedeli", 0.02),
    ("Şehir vergisi", 0.01)
)

def ucret_hesapla(toplam, index=0):
    if index == len(ucretler):
        return toplam

    ucret_adi, oran = ucretler[index]

    yeni_toplam = toplam * (1 + oran)

    print(ucret_adi, ":", round(yeni_toplam - toplam, 2), "$")

    return ucret_hesapla(yeni_toplam, index + 1)

def odeme_al(bilet, siparisler):
    bilet_toplami = bilet["bilet_toplami"]

    bufe_toplami = 0

    for siparis in siparisler:
        bufe_toplami += siparis["adet"] * siparis["fiyat"]

    ara_toplam = bilet_toplami + bufe_toplami

    print("\n----- ÖDEME DETAYLARI -----")

    son_toplam = ucret_hesapla(ara_toplam)

    seans_index = bilet["seans_index"]
    secilen_seans = filmler[bilet["film"]]["seanslar"][seans_index]
    secilen_seans["bos_koltuk"] -= bilet["bilet_adedi"]
    filmler[bilet["film"]]["satilan_bilet"] += bilet["bilet_adedi"]

    print("Ödeme sonrasi kalan koltuk:", secilen_seans["bos_koltuk"])
    

    print("---------------------------")
    print("ÖDENECEK TOPLAM:", round(son_toplam, 2), "$")

    print("Bilet toplami:", bilet_toplami, "$")
    print("Büfe toplami:", bufe_toplami, "$")
    print("Ara toplam:", ara_toplam, "$")

    print("\n========== ÖDEME FİŞİ ==========")
    print("Bilet:", bilet["film"])
    print("Seans:", bilet["seans"])
    print("Bilet adedi:", bilet["bilet_adedi"])

    print("\nBüfe siparişleri:")
    for siparis in siparisler:
        print(
            siparis["urun"],
            "x", siparis["adet"],
            "=", siparis["adet"] * siparis["fiyat"], "$"
        )

    print("================================")
    print("ÖDENECEK TOPLAM:", round(son_toplam, 2), "$")
    print("================================")
    return son_toplam



def menu_goster():
    print("-----SİNEMA BÜFESİ-----")

    for urun, fiyat in menu.items():
        print(urun, "-", fiyat, "$")

#menu_goster()

def film_ekle():

    film_adi = input("Film adi giriniz: ")
    turler = input("Film türünü giriniz: ")
    tur_listesi = []

    for tur in turler.split(","):
        tur_listesi.append(tur.strip())

    seanslar = []

    while True:

        saat = input("Seans saatini giriniz: ")
        fiyat = float(input("Bilet fiyatini giriniz: "))
        kapasite = int(input("Salon kapasitesini giriniz: "))

        seans = {
            "saat": saat,
            "fiyat": fiyat,
            "kapasite": kapasite,
            "bos_koltuk": kapasite
        }

        seanslar.append(seans)

        cevap = input("Başka seans eklemek ister misiniz? (E/H): ")
        if cevap.upper() == "H":
            break
    
    filmler[film_adi] = {
        "turler": set(tur_listesi),
        "seanslar": seanslar,
        "satilan_bilet": 0
    }

    print("Film basariyla eklendi.")

#film_ekle()


def filmleri_goster():
    print("\n----- GÖSTERİMDEKİ FİLMLER -----")

    if not filmler:
        print("Henüz film eklenmedi.")
        return

    film_listesi = list(map(
        lambda film: film[0],
        filmler.items()
    ))

    for film_adi in film_listesi:
        bilgiler = filmler[film_adi]

        print("\nFilm:", film_adi)
        print("Türler:", bilgiler["turler"])

        for seans in bilgiler["seanslar"]:
            print("Saat:", seans["saat"])
            print("Fiyat:", seans["fiyat"])
            print("Boş koltuk:", seans["bos_koltuk"])

#filmleri_goster()

def film_ara():

    aranan_film = input("Aramak istediğiniz filmi giriniz: ").strip().lower()

    for film_adi in filmler:

        if film_adi.lower() == aranan_film:
            print("Aradiginiz film bulundu.")
            print("Film adi: ", film_adi)
            print("Turler: ", filmler[film_adi]["turler"])
            return

    print("Aradiginiz film bulunamadi.")

#film_ara()


def tur_ile_film_ara():
    aranan_tur = input("Aramak istediğiniz film türü: ").strip().lower()

    bulunan_filmler = list(filter(
        lambda oge: any(
            tur.lower() == aranan_tur
            for tur in oge[1]["turler"]
        ),
        filmler.items()
    ))

    if not bulunan_filmler:
        print("Bu türde bir film bulunamadı.")
        return

    for film_adi, bilgiler in bulunan_filmler:
        print("Film bulundu:", film_adi)
        print("Türler:", bilgiler["turler"])

#tur_ile_film_ara()

def fiyat_ile_film_ara():

    max_fiyat = float(input("MAksimum bilet fiyatini giriniz: "))
    film_bulundu = False

    for film_adi, bilgiler in filmler.items():
        for seans in bilgiler["seanslar"]:

            if seans["fiyat"] <= max_fiyat:
                print("Film: ", film_adi)
                print("Seans: ", seans["saat"])
                print("Fiayt: ", seans["fiyat"], "$")
                film_bulundu = True

    if film_bulundu == False:
        print("Aradiginiz fiyata uygun film bulunamadi.")

#fiyat_ile_film_ara()

def bilet_rezerve_et():
    aranan_film = input("Hangi filmi izlemek istiyorsunuz? ").strip().lower()

    film_adi = None

    for isim in filmler:
        if isim.lower() == aranan_film:
            film_adi = isim
            break

    if film_adi is None:
        print("Maalesef izlemek istediginiz film bulunamadi.")
        return None

    print("Mevcut seanslar:")

    for i, seans in enumerate(filmler[film_adi]["seanslar"]):
        print(i + 1, "-", seans["saat"])

    seans_secimi = int(input("Seans numarasini seciniz: "))

    if seans_secimi < 1 or seans_secimi > len(filmler[film_adi]["seanslar"]):
        print("Gecersiz seans secimi.")
        return None

    secilen_seans = filmler[film_adi]["seanslar"][seans_secimi - 1]

    bilet_adedi = int(input("Kac bilet almak istiyorsunuz? "))

    if bilet_adedi <= 0:
        print("Bilet adedi en az 1 olmalidir.")
        return None

    if bilet_adedi > secilen_seans["bos_koltuk"]:
        print("Yeterli bos koltuk bulunmuyor.")
        return None

    #secilen_seans["bos_koltuk"] -= bilet_adedi

    bilet_toplami = bilet_adedi * secilen_seans["fiyat"]

    print("Rezervasyon tamamlandi!")
    print("Kalan bos koltuk:", secilen_seans["bos_koltuk"])

    return {
        "film": film_adi,
        "seans": secilen_seans["saat"],
        "seans_index": seans_secimi - 1,
        "bilet_adedi": bilet_adedi,
        "bilet_toplami": bilet_toplami
    }

#bilet_rezerve_et()


def bufe_siparisi():

    print("-----BÜFE MENÜSÜ-----")

    for urun, fiyat in menu.items():
        print(urun, "-", fiyat, "$")

    siparisler = []

    while True:
        urun_adi = input("Hangi ürünü almak istersiniz?").strip().lower()
        urun_adi = urun_adi.capitalize()

        if urun_adi not in menu:
            print("İstediğiniz ürün menüde bulunmamaktadir.")
            continue

        adet = int(input("Kaç adet istersiniz?"))

        if adet <=0:
            print("Adet en az 1 olmalidir.")
            continue
        siparisler.append({
            "urun": urun_adi,
            "adet": adet,
            "fiyat": menu[urun_adi]
        })

        devam = input("Başka ürün eklemek ister misiniz? (E/H): ")

        if devam.upper() == "H":
            break

    print("Siparişiniz başariyla alindi.")
    print(siparisler)

    toplam = reduce(
    lambda toplam, siparis: toplam + siparis["fiyat"] * siparis["adet"],
    siparisler,
    0)

    print("Büfe sipariş toplaminiz: ", toplam, "$")

    return siparisler, toplam

#bufe_siparisi()

def musteri_ekle():

    musteri_adi = input("Müşteri adini giriniz: ")

    if musteri_adi in musteriler:
        print("Bu müşteri zaten kayitli")
        return
    musteriler[musteri_adi] = {
        "siparis_gecmisi": []
    }

    print("Müşteri basariyla eklenmiştir.")

#musteri_ekle()

def musteri_gecmisi_goster():
    aranan = input("Siparis geçmişini görmek istediğiniz müşteri: ").strip().lower()

    musteri_adi = None

    for isim in musteriler:
        if isim.lower() == aranan:
            musteri_adi = isim
            break

    if musteri_adi is None:
        print("Malesef bu müşteri kaydi bulunmamaktadir.")
        return

    gecmis = musteriler[musteri_adi]["siparis_gecmisi"]

    if len(gecmis) == 0:
        print("Bu müşterinin henuz siparisi bulunmamaktadir.")
    else:
        for siparis in gecmis:
            bilet = siparis["bilet"]

            print("\n----- SİPARİŞ GEÇMİŞİ -----")
            print("Film:", bilet["film"])
            print("Seans:", bilet["seans"])
            print("Bilet adedi:", bilet["bilet_adedi"])
            print("Bilet toplami:", bilet["bilet_toplami"], "$")
            print("Büfe toplami:", siparis["bufe_toplami"], "$")
            print("Büfe ürünleri:")
            for urun in siparis["bufe_siparisleri"]:
                print(urun["urun"], "x", urun["adet"])
            print("Ödenen toplam:", round(siparis["odenen_toplam"], 2), "$")
            print("---------------------------")

#musteri_gecmisi_goster()

def musteri_siparisleri():
    aranan = input("Müşteri adini giriniz: ").strip().lower()

    musteri_adi = None

    for isim in musteriler:
        if isim.strip().lower() == aranan:
            musteri_adi = isim
            break

    if musteri_adi is None:
        print("Bu müşteri kaydi bulunmamaktadir.")
        return

    print("Musteri bulundu:", musteri_adi)

    bilet = bilet_rezerve_et()

    if bilet is None:
        print("Bilet rezervasyonu yapilamadi.")
        return

    siparisler, toplam = bufe_siparisi()

    son_toplam = odeme_al(bilet, siparisler)

    musteriler[musteri_adi]["siparis_gecmisi"].append({
         "bilet": bilet,
         "bufe_siparisleri": siparisler,
         "bufe_toplami": toplam,
         "odenen_toplam": son_toplam
    })

    print("Bilet ve büfe siparişi müşteri geçmişine kaydedildi.")

def populer_filmleri_goster():

    if len(filmler) == 0:
        print("Henüz kayıtlı film bulunmamaktadır.")
        return

    sirali_filmler = sorted(
        filmler.items(),
        key=lambda film: film[1]["satilan_bilet"],
        reverse=True
    )

    print("\n----- POPÜLER FİLMLER -----")

    for film in sirali_filmler:
        print(
            "Film:", film[0],
            "| Satılan bilet:", film[1]["satilan_bilet"]
        )

    print("--------------------------")

def ana_menu():

    while True:
        print("\n========== SİNEMA BİLET SİSTEMİ ==========")
        print("1 - Film ekle")
        print("2 - Filmleri göster")
        print("3 - Film ara")
        print("4 - Türe göre film ara")
        print("5 - Fiyata göre film ara")
        print("6 - Müşteri ekle")
        print("7 - Bilet ve büfe siparişi")
        print("8 - Müşteri sipariş geçmişi")
        print("9 - Popüler filmleri göster")
        print("10 - Büfe menüsünü göster")
        print("0 - Çıkış")
        print("==========================================")

        try:
            secim = input("Yapmak istediğiniz işlemi seçiniz: ")

            if secim == "1":
                film_ekle()

            elif secim == "2":
                filmleri_goster()

            elif secim == "3":
                film_ara()

            elif secim == "4":
                tur_ile_film_ara()

            elif secim == "5":
                fiyat_ile_film_ara()

            elif secim == "6":
                musteri_ekle()

            elif secim == "7":
                musteri_siparisleri()

            elif secim == "8":
                musteri_gecmisi_goster()

            elif secim == "9":
                populer_filmleri_goster()

            elif secim == "10":
                menu_goster()

            elif secim == "0":
                print("Programdan çıkılıyor. İyi günler!")
                break

            else:
                print("Geçersiz seçim. Lütfen tekrar deneyiniz.")

        except ValueError:
            print("Hatalı giriş! Lütfen tekrar deneyiniz.")


ana_menu()





    
