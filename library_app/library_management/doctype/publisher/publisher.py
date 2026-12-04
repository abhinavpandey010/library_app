# Copyright (c) 2026, Abhinav and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class Publisher(Document):
    def before_save(self):
        self.publisher_name = self.publisher_name.strip()