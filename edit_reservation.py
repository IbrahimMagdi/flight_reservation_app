import tkinter as tk
from tkinter import ttk, messagebox
from database import get_reservation, update_reservation

class EditReservationPage(ttk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.entries = {}
        self.current_id = None
        self.build()

    def build(self):
        self.columnconfigure(1, weight=1)
        ttk.Label(self, text="Edit Reservation", font=("Segoe UI", 16, "bold")).grid(row=0, column=0, columnspan=2, pady=(20, 10))
        fields = [
            ("Name", "name"),
            ("Flight Number", "flight_number"),
            ("Departure", "departure"),
            ("Destination", "destination"),
            ("Date (YYYY-MM-DD)", "date"),
            ("Seat Number", "seat_number"),
        ]
        for idx, (label, key) in enumerate(fields, start=1):
            ttk.Label(self, text=label).grid(row=idx, column=0, sticky="e", padx=(20, 10), pady=6)
            entry = ttk.Entry(self)
            entry.grid(row=idx, column=1, sticky="ew", padx=(0, 20), pady=6)
            self.entries[key] = entry

        actions = ttk.Frame(self)
        actions.grid(row=len(fields) + 1, column=0, columnspan=2, pady=15)
        ttk.Button(actions, text="Update", command=self.update).grid(row=0, column=0, padx=8, ipadx=10)
        ttk.Button(actions, text="Back", command=lambda: self.controller.show_frame("ReservationsPage")).grid(row=0, column=1, padx=8, ipadx=10)

    def load(self, res_id: int):
        self.current_id = res_id
        row = get_reservation(res_id)
        if not row:
            messagebox.showerror("Not Found", f"Reservation ID {res_id} not found.")
            self.controller.show_frame("ReservationsPage")
            return
        for key in self.entries:
            self.entries[key].delete(0, tk.END)
            self.entries[key].insert(0, row[key])

    def update(self):
        if self.current_id is None:
            return
        data = {k: e.get().strip() for k, e in self.entries.items()}
        if not all(data.values()):
            messagebox.showwarning("Missing Data", "Please fill in all fields.")
            return
        update_reservation(self.current_id, **data)
        messagebox.showinfo("Updated", f"Reservation {self.current_id} updated.")
        self.controller.show_frame("ReservationsPage")