library = {
    "python101": "Available",
    "dataScience": "Available",
    "algorithms": "Available"
}

borrowed_books = set()

print(library)
print(borrowed_books)

while True:
    print("\n--- MINI LIBRARY SYSTEM ---")
    print("1 - Add Book")
    print("2 - Borrow Book")
    print("3 - Return Book")
    print("4 - View All Books")
    print("5 - Exit")

    secim = input("Bir işlem seçiniz: ")

    if secim == "5":
        print("Programdan çikiliyor...")
        break

    elif secim == "1":
        kitap = input("Eklenecek kitap adi: ").strip().lower()

        if kitap in library:
            print("Bu kitap zaten kütüphanede mevcut.")
        else:
            library[kitap] = "Available"
            print("Kitap başariyla eklendi.")

    elif secim == "2":
        kitap = input("Ödünç alinacak kitap adi: ").strip().lower()

        if kitap not in library:
            print("Bu kitap kütüphanede bulunmuyor.")

        elif library[kitap] == "Ödünç alinmiş":
            print("Bu kitap zaten ödünç alinmiş.")

        else:
            library[kitap] = "Ödünç alinmiş"
            borrowed_books.add(kitap)
            print("Kitap basariyla ödünç alindi.")

    elif secim == "3":
        kitap = input("İade dilecek kitap adi: ").strip().lower()

        if kitap not in library:
            print("Bu kitap kütüphanede bulunmuyor.")

        elif library[kitap] == "Available":
            print("Kitap zaten kütüphanede mevcut. ")

        else:
            library[kitap] = "Available"
            borrowed_books.remove(kitap)
            print("Kitap basariyla iade edildi.")

    elif secim == "4":
        print("\n--- KÜTÜPHANEDEKİ KİTAPLAR ---")

        for kitap, durum in library.items():
            print(kitap, ":", durum)

        print("Toplam kitap sayisi:", len(library))
        print("Ödünç alinan kitap sayisi:", len(borrowed_books))
        print("Mevcut kitap sayisi:", len(library) - len(borrowed_books))

    else:
        print("Geçersiz seçim! Lütfen 1-5 arasinda seçim yapiniz.")



