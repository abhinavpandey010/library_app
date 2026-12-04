# Copyright (c) 2026, Abhinav and contributors
# For license information, please see license.txt
import frappe
from frappe.model.document import Document


class Book(Document):

    def before_insert(self):
        self.available_quantity = self.quantity

    def validate(self):
        # Check duplicate ISBN
        existing_book = frappe.db.exists(
            "Book",
            {
                "isbn": self.isbn,
                "name": ["!=", self.name]
            }
        )

        if existing_book:
            frappe.throw("A book with this ISBN already exists.")

        # Validate quantities
        if self.quantity < 0:
            frappe.throw("Total quantity cannot be negative.")

        if self.available_quantity < 0:
            frappe.throw("Available quantity cannot be negative.")

        if self.available_quantity > self.quantity:
            frappe.throw(
                "Available quantity cannot exceed total quantity."
            )


@frappe.whitelist()
def get_book_summary(book_name):
    book = frappe.get_doc("Book", book_name)

    author_name = frappe.db.get_value(
        "Author", book.author, "author_name"
    )

    publisher_name = None

    if book.publisher:
        publisher_name = frappe.db.get_value(
            "Publisher", book.publisher, "publisher_name"
        )

    return {
        "book_title": book.book_title,
        "isbn": book.isbn,
        "author": author_name,
        "publisher": publisher_name,
        "total_quantity": book.quantity,
        "available_quantity": book.available_quantity
    }