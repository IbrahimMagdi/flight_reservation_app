import tkinter as tk
from tkinter import ttk, messagebox
from database import list_reservations, delete_reservation

class ReservationsPage(ttk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.tree = None
        self.build()
        self.bind("<Visibility>", lambda e: self.refresh())

    def build(self):
        ttk.Label(self, text="Reservations", font=("Segoe UI", 16, "bold")).pack(pady=(20, 10))

        columns = ("id", "name", "flight_number", "departure", "destination", "date", "seat_number")
        self.tree = ttk.Treeview(self, columns=columns, show="headings", height=12)
        for col in columns:
            self.tree.heading(col, text=col.capitalize())
            self.tree.column(col, width=120 if col != "name" else 160, anchor=tk.CENTER)
        self.tree.pack(fill=tk.BOTH, expand=True, padx=16)

        btns = ttk.Frame(self)
        btns.pack(pady=10)
        ttk.Button(btns, text="Edit Selected", command=self.edit_selected).grid(row=0, column=0, padx=6)
        ttk.Button(btns, text="Delete Selected", command=self.delete_selected).grid(row=0, column=1, padx=6)
        ttk.Button(btns, text="Back", command=lambda: self.controller.show_frame("HomePage")).grid(row=0, column=2, padx=6)

    def refresh(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        for row in list_reservations():
            self.tree.insert("", tk.END, values=(row["id"], row["name"], row["flight_number"], row["departure"], row["destination"], row["date"], row["seat_number"]))

    def selected_id(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showinfo("No Selection", "Please select a reservation.")
            return None
        return int(self.tree.item(sel[0], "values")[0])

    def edit_selected(self):
        res_id = self.selected_id()
        if res_id is not None:
            self.controller.show_edit_page(res_id)

    def delete_selected(self):
        res_id = self.selected_id()
        if res_id is None:
            return
        if messagebox.askyesno("Confirm Delete", f"Delete reservation ID {res_id}?"):
            delete_reservation(res_id)
            self.refresh()