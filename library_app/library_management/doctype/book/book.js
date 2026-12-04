// Copyright (c) 2026, Abhinav and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Book", {
// 	refresh(frm) {

// 	},
// });
frappe.ui.form.on("Book", {
    refresh(frm) {
        if (!frm.is_new()) {
            frm.add_custom_button("Get Book Summary", function () {

                frappe.call({
                    method: "library_app.library_management.doctype.book.book.get_book_summary",
                    args: {
                        book_name: frm.doc.name
                    },
                    callback: function (r) {
                        if (r.message) {
                            frappe.msgprint({
                                title: "Book Summary",
                                message: `
                                    <b>Title:</b> ${r.message.book_title}<br>
                                    <b>ISBN:</b> ${r.message.isbn}<br>
                                    <b>Author:</b> ${r.message.author || "-"}<br>
                                    <b>Publisher:</b> ${r.message.publisher || "-"}<br>
                                    <b>Total Quantity:</b> ${r.message.total_quantity}<br>
                                    <b>Available Quantity:</b> ${r.message.available_quantity}
                                `
                            });
                        }
                    }
                });

            });
        }
    }
});