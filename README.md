# Library Management System

A Library Management System built using the **Frappe Framework, Python, and MariaDB**. This application manages books, authors, publishers, and book issuing and returning operations.

## Features

- Manage books, authors, and publishers.
- Maintain book details and quantities.
- Link books with their respective authors and publishers.
- Issue books to borrowers.
- Return issued books.
- Automatically update available book quantities.
- Validate duplicate ISBN numbers.
- Display book details using a custom button.
- Provide REST API endpoints for retrieving and creating records.

## Technology Stack

- Framework: Frappe Framework
- Backend: Python
- Database: MariaDB
- Frontend: JavaScript
- API Testing: Postman
- Version Control: Git and GitHub

## DocTypes

| DocType | Purpose |
|---|---|
| Author | Stores author information |
| Publisher | Stores publisher information |
| Book | Stores book details and quantities |
| Book Issue | Manages book issuing and returning |

## Application Logic

- `before_save`: Cleans author and publisher names.
- `validate`: Checks ISBN uniqueness and validates book quantities.
- `on_submit`: Decreases available quantity when a book is issued.
- `on_cancel`: Restores available quantity when an issue is cancelled.
- Book return method: Updates the return date and restores available quantity.

## ORM Operations

The project demonstrates:

- `frappe.get_doc()` – Fetch an existing document.
- `frappe.db.get_list()` – Retrieve multiple records.
- `frappe.new_doc().insert()` – Create and save a new document.

## REST API

Base URL:

`http://localhost:8000`

### Get all books

`GET /api/resource/Book`

### Get one book

`GET /api/resource/Book/Malgudi%20Days`

### Create a book

`POST /api/resource/Book`

Example JSON:

```json
{
  "book_title": "The Blue Umbrella",
  "isbn": "9788171673407",
  "author": "R. K. Narayan",
  "publisher": "Penguin Random House",
  "quantity": 5,
  "available_quantity": 5
}
```

### Custom API methods

| Method | Endpoint |
|---|---|
| GET | `/api/method/library_app.library_management.api.get_books` |
| GET | `/api/method/library_app.library_management.api.get_book_details?book_name=Malgudi%20Days` |
| POST | `/api/method/library_app.library_management.api.create_author` |

### Authentication

Token authentication:

`Authorization: token API_KEY:API_SECRET`

The API was tested using Postman and cURL.

## Installation

From an existing Frappe Bench:

```bash
bench get-app https://github.com/abhinavpandey010/library_app.git
bench --site your-site-name install-app library_app
```

Start the development server:

```bash
bench start
```

## Screenshots

Project screenshots are available in the `screenshots/` directory.


## Project Screenshots

### 1. DocType List
![DocType List](screenshots/01-doctypes.png)

### 2. Author Management
![Author Management](screenshots/02-author.png)

### 3. Publisher Management
![Publisher Management](screenshots/03-publisher.png)

### 4. Book Management
![Book Management](screenshots/04-book-record.png)

### 5. Book Summary
![Book Summary](screenshots/05-book-summary.png)

### 6. Book Issue and Return
![Book Issue and Return](screenshots/06-book-issue-return.png)

### 7. REST API Testing
![REST API Testing](screenshots/07-rest-api.png)

## Author

**Abhinav Pandey**

GitHub: https://github.com/abhinavpandey010

## License

MIT License