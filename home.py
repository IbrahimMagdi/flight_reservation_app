import tkinter as tk
from tkinter import ttk

class HomePage(ttk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.build()

    def build(self):
        self.columnconfigure(0, weight=1)
        title = ttk.Label(self, text="✈️ Flight Reservation App", font=("Segoe UI", 18, "bold"))
        title.grid(row=0, column=0, pady=(40, 10))

        subtitle = ttk.Label(self, text="Choose an action", font=("Segoe UI", 11))
        subtitle.grid(row=1, column=0, pady=(0, 20))

        btn_frame = ttk.Frame(self)
        btn_frame.grid(row=2, column=0, pady=10)

        book_btn = ttk.Button(btn_frame, text="Book Flight", command=lambda: self.controller.show_frame("BookingPage"))
        view_btn = ttk.Button(btn_frame, text="View Reservations", command=lambda: self.controller.show_frame("ReservationsPage"))

        book_btn.grid(row=0, column=0, padx=10, ipadx=10, ipady=6)
        view_btn.grid(row=0, column=1, padx=10, ipadx=10, ipady=6)