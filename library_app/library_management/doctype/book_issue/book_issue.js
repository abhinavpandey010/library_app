// Copyright (c) 2026, Abhinav and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Book Issue", {
// 	refresh(frm) {

// 	},
// });
frappe.ui.form.on("Book Issue", {
    refresh(frm) {
        if (frm.doc.docstatus === 1 && !frm.doc.return_date) {

            frm.add_custom_button("Return Book", function () {

                frappe.confirm(
                    "Are you sure you want to return this book?",
                    function () {

                        frm.call("mark_as_returned").then(() => {
                            frm.reload_doc();
                        });

                    }
                );

            });
        }
    }
});