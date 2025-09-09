import tkinter as tk
from tkinter import ttk, messagebox
from database import create_reservation

class BookingPage(ttk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.entries = {}
        self.build()

    def build(self):
        self.columnconfigure(1, weight=1)
        ttk.Label(self, text="Book Flight", font=("Segoe UI", 16, "bold")).grid(row=0, column=0, columnspan=2, pady=(20, 10))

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

        ttk.Button(actions, text="Submit", command=self.submit).grid(row=0, column=0, padx=8, ipadx=10)
        ttk.Button(actions, text="Back", command=lambda: self.controller.show_frame("HomePage")).grid(row=0, column=1, padx=8, ipadx=10)

    def submit(self):
        data = {k: e.get().strip() for k, e in self.entries.items()}
        if not all(data.values()):
            messagebox.showwarning("Missing Data", "Please fill in all fields.")
            return
        try:
            res_id = create_reservation(**data)
            messagebox.showinfo("Success", f"Reservation created (ID: {res_id}).")
            for e in self.entries.values():
                e.delete(0, tk.END)
            self.controller.show_frame("ReservationsPage")
        except Exception as e:
            messagebox.showerror("Error", str(e))