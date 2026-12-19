import os

from library_app.file_handler import(
    load_library,
    save_library,
    export_to_csv,
    import_from_csv
)

from library_app.book_operations import(
    add_book,
    view_books,
    search_books,
    delete_book
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

JSON_FILE = os.path.join(BASE_DIR, "data", "library.json")
CSV_FILE = os.path.join(BASE_DIR, "data", "library.csv")

#JSON_FILE = "personel_library_manager/data/library.json" #Kitapların kalıcı olarak saklanacağı dosyanın yolu.
#CSV_FILE = "personel_library_manager/data/library.csv" #CSV import ve export işlemlerinde kullanılacak dosyanın yolu.

def main_menu():
    print("\n===== Personel Library Manager =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Books")
    print("4. Delete Book")
    print("5. Export to CSV")
    print("6. Import from CSV")
    print("7. Exit")

    choice = input("Enter your choice: ")
    return choice

def main():
    books = load_library(JSON_FILE) #Program açıldığında kayıtlı kitapları yükler.

    if not os.path.exists(JSON_FILE):
        save_library(JSON_FILE, books)

    while True:
        choice = main_menu()

        if choice == "1":
            add_book(books)
            save_library(JSON_FILE, books)

        elif choice == "2":
            view_books(books)

        elif choice == "3":
            search_books(books)

        elif choice == "4":
            delete_book(books)
            save_library(JSON_FILE, books)

        elif choice == "5":
            export_to_csv(books, CSV_FILE)
            print("Books exported successfully.")

        elif choice == "6":
            imported_books = import_from_csv(CSV_FILE)
            books.extend(imported_books) #CSV'den gelen kitapları mevcut listeye ekler.
            save_library(JSON_FILE, books)

        elif choice == "7":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__": #Bu kod sayesinde main.py dosyasını doğrudan çalıştırdığımızda main() fonksiyonu başlatılır.
    main()
