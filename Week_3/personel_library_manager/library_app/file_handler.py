import json 
import csv 
import os 

def load_library(filepath):
    if not os.path.exists(filepath):
        return[]

    try:
        with open(filepath, "r", encoding="utf-8") as file:
            books = json.load(file) #JSON dosyasındaki verileri Python veri yapısına dönüştürür.
            return books

    except json.JSONDecodeError: #JSON verisi bozuksa hatayı yakalar
        print("Error: Invalid JSON file.")
        return[]

def save_library(filepath, books):
    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(books, file, indent=4) #Python verisini JSON dosyasına kaydeder.

def export_to_csv(books, filepath):
    with open(filepath, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["title", "author", "year", "genre"]
        )

        writer.writeheader()
        writer.writerows(books)

def import_from_csv(filepath):
    books = []

    try:
        with open(filepath, "r", encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file) #CSV satırlarını Dictionary olarak okur.

            for row in reader:
                row["year"] = int(row["year"])
                books.append(row)

        return books

    except FileNotFoundError:
        print("Error: CSV file not found.")
        return[]

    except ValueError:
        print("Error: Invalid year.")
        return[]
