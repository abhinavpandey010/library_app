# Copyright (c) 2026, Abhinav and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class Author(Document):
    def before_save(self):
        self.author_name = self.author_name.strip()
