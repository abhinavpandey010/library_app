# Copyright (c) 2026, Abhinav and contributors
# For license information, please see license.txt
import frappe
from frappe.model.document import Document


class BookIssue(Document):

    def validate(self):
        if self.due_date < self.issue_date:
            frappe.throw("Due Date cannot be before Issue Date.")

        book = frappe.get_doc("Book", self.book)

        if book.available_quantity <= 0:
            frappe.throw("This book is currently unavailable.")

    def on_submit(self):
        book = frappe.get_doc("Book", self.book)

        if book.available_quantity <= 0:
            frappe.throw("No copies are available.")

        book.available_quantity -= 1
        book.save()

    def on_cancel(self):
        book = frappe.get_doc("Book", self.book)

        book.available_quantity += 1
        book.save()

    @frappe.whitelist()
    def mark_as_returned(self):
        if self.docstatus != 1:
            frappe.throw("Only submitted book issues can be returned.")

        if self.return_date:
            frappe.throw("This book has already been returned.")

        # Increase available book quantity
        frappe.db.sql("""
            UPDATE `tabBook`
            SET available_quantity = available_quantity + 1
            WHERE name = %s
        """, self.book)

        # Update the submitted Book Issue record
        self.db_set("return_date", frappe.utils.today())

        frappe.msgprint("Book returned successfully.")