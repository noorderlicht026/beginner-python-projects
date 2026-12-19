import requests

def lookup_book(title):
    url = "https://openlibrary.org/search.json"

    params = {"title": title} #Aranacak kitap adını Dictionary olarak saklar.

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status() #HTTP hatalarını kontrol eder.

        data = response.json() #JSON cevabını Python verisine dönüştürür.

        if data["docs"]: #Bulunan kitapların listesidir.
            book = data["docs"][0] #İlk bulunan kitabı alır.

            author = book.get("author_name", ["Unknown"])[0] #İlk yazarın adını alır.
            year = book.get("first_publish_year") #İlk yayın yılını alır.

            return author, year #Yazar adını ve yayın yılını döndürür.

        print("Book not found in Open Library.")
        return None, None #Kitap bulunamadığında boş değerler döndürür.
    
    except requests.exceptions.Timeout: #Sunucu zamanında cevap vermezse hatayı yakalar.
        print("Error: Request timed out.")
        return None, None

    except requests.exceptions.ConnectionError: #Bağlantı kurulamazsa hatayı yakalar.
        print("Error: Internet connection failed.")
        return None, None

if __name__ == "__main__":
    author, year = lookup_book("Dune") #API üzerinden Dune kitabını arar.

    print("Author:", author)
    print("Year:", year)
    