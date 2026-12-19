from library_app.api_lookup import lookup_book

def add_book(books):
    title = input("Enter book title: ")

    choice = input("Search in Open Library? (y/n): ").lower()

    author = None #Başlangıçta yazar bilgisi olmadığını belirtir.
    year = None #Başlangıçta yayın yılı olmadığını belirtir.

    if choice == "y": #API aramasını başlatır.
        author, year = lookup_book(title) #API'den kitap bilgilerini alır.

    if not author: #Yazar bulunamazsa kullanıcıya sorar.
        author = input("Enter author: ")
    else:
        print("Author:", author)

    if not year:
        while True:
            try:
                year = int(input("Enter publication year: "))
                break
            except ValueError:
                print("Error: Please enter a valid year.")
    else:
        print("Year:", year)

    genre = input("Enter genre: ")

    book = {
        "title": title,
        "author": author,
        "year": year,
        "genre": genre
    }

    books.append(book)
    print("Book added successfully.")

def view_books(books):
    if not books:
        print("The library is empty.")
        return

    for book in books:
        print(f"Title: {book['title']}")
        print(f"Author: {book['author']}")
        print(f"Year: {book['year']}")
        print(f"Genre: {book['genre']}")
        print("-" * 30) #30 adet tire oluşturarak kitapları birbirinden ayırır.

def search_books(books):
    keyword = input("Enter title or author: ").lower()

    results = [] #Arama sonuçları için boş liste oluşturur.

    for book in books:
        if keyword in book["title"].lower() or keyword in book["author"].lower():
            results.append(book) #Eşleşen kitabı sonuç listesine ekler.

    if results:
        view_books(results) #Bulunan kitapları ekranda gösterir.
    else:
        print("No matching books found.")

def delete_book(books):
    title = input("Enter book title to delete: ").lower()

    for book in books:
        if book["title"].lower() == title:
            books.remove(book)
            print("Book deleted successfully.")
            return

    print("Book not found.")


