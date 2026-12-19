# Week 3 - Personal Library Manager

## Project Description

A Python application for managing a personal book library.

## Features

- Add, view, search and delete books
- Save and load books using JSON
- Import and export books using CSV
- Error handling and input validation
- Automatic book information lookup using Open Library API
- Manual input when API lookup fails

## Python Topics

- Functions
- Lists and Dictionaries
- Modules and Packages
- Errors and Exceptions
- File I/O
- OS Module
- JSON and CSV
- Requests and API Integration

## Installation

Open the personel_library_manager folder in the terminal.

Install the required library:

    pip install -r requirements.txt

## Run the Program

    python main.py

## Project Structure

    personel_library_manager/
    ├── library_app/
    │   ├── __init__.py
    │   ├── file_handler.py
    │   ├── book_operations.py
    │   └── api_lookup.py
    ├── data/
    │   ├── library.json
    │   └── library.csv
    ├── requirements.txt
    └── main.py

## Bonus Feature

Open Library API integration automatically retrieves
the author and publication year of a book when available.
