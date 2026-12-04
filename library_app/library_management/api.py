import frappe


@frappe.whitelist()
def get_books():
    """Fetch all books using frappe.db.get_list()."""

    books = frappe.db.get_list(
        "Book",
        fields=[
            "name",
            "book_title",
            "isbn",
            "author",
            "publisher",
            "quantity",
            "available_quantity"
        ],
        order_by="book_title asc"
    )

    return books


@frappe.whitelist()
def get_book_details(book_name):
    """Fetch one book using frappe.get_doc()."""

    book = frappe.get_doc("Book", book_name)

    return {
        "name": book.name,
        "title": book.book_title,
        "isbn": book.isbn,
        "author": book.author,
        "publisher": book.publisher,
        "quantity": book.quantity,
        "available_quantity": book.available_quantity
    }


@frappe.whitelist()
def create_author(author_name, email=None):
    """Create an Author using frappe.new_doc().insert()."""

    author = frappe.new_doc("Author")
    author.author_name = author_name
    author.email = email

    author.insert()

    return {
        "message": "Author created successfully",
        "author_id": author.name
    }