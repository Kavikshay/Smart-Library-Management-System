# Smart Library Management System

A Python-based command-line application for managing a library's books, members, and borrowing records.

## Features

### Book Management
- Search books using the Open Library API.
- Add all or selected API search results to the library.
- View all library books.
- Search books by title or author.
- Remove books.

### Member Management
- Register new members.
- View all registered members.
- Search members by ID.
- Remove members.

### Borrowing Management
- Borrow books.
- Return books.
- View borrowing history.
- View currently borrowed books.

### Reports
- View library statistics.
- View available books and their categories.

## Technologies Used
- Python
- CSV
- Requests
- pathlib
- os
- datetime
- Open Library API

## Installation

1. Clone this repository.
2. Install the required library:

   `pip install -r requirements.txt`

3. Run the application:

   `python main.py`

## API

This project uses the [Open Library Search API](https://openlibrary.org/developers/api) to retrieve book information.

## Future Improvements
- Improve transaction tracking.
- Add category-based book browsing.
- Add popular book statistics.
- Improve duplicate book detection.
- Improve input validation and error handling.

## Author

Created as a Python OOP practice project.
