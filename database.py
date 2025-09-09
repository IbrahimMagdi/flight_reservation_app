import sqlite3
from typing import Optional

DB_NAME = "flights.db"

def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db() -> None:
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS reservations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                flight_number TEXT NOT NULL,
                departure TEXT NOT NULL,
                destination TEXT NOT NULL,
                date TEXT NOT NULL,
                seat_number TEXT NOT NULL
            );
            """
        )
        conn.commit()

def create_reservation(name: str, flight_number: str, departure: str, destination: str, date: str, seat_number: str) -> int:
    with get_connection() as conn:
        cur = conn.execute(
            """
            INSERT INTO reservations (name, flight_number, departure, destination, date, seat_number)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (name, flight_number, departure, destination, date, seat_number),
        )
        conn.commit()
        return cur.lastrowid

def list_reservations():
    with get_connection() as conn:
        cur = conn.execute("SELECT * FROM reservations ORDER BY id DESC")
        return cur.fetchall()

def get_reservation(res_id: int):
    with get_connection() as conn:
        cur = conn.execute("SELECT * FROM reservations WHERE id = ?", (res_id,))
        return cur.fetchone()

def update_reservation(res_id: int, name: str, flight_number: str, departure: str, destination: str, date: str, seat_number: str) -> None:
    with get_connection() as conn:
        conn.execute(
            """
            UPDATE reservations
            SET name = ?, flight_number = ?, departure = ?, destination = ?, date = ?, seat_number = ?
            WHERE id = ?
            """,
            (name, flight_number, departure, destination, date, seat_number, res_id),
        )
        conn.commit()

def delete_reservation(res_id: int) -> None:
    with get_connection() as conn:
        conn.execute("DELETE FROM reservations WHERE id = ?", (res_id,))
        conn.commit()